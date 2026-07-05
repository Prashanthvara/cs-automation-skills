#!/usr/bin/env python3
"""Score a portfolio export into risk queues. Stdlib only.

Usage: python3 score.py portfolio.csv [--as-of YYYY-MM-DD]
Weights and bounds mirror references/scoring_model.md.
"""
import argparse
import csv
import sys
from datetime import date, datetime


def linear(value, full_at, zero_at):
    """Map value linearly to 0..1: 1.0 at full_at, 0.0 at zero_at."""
    if full_at == zero_at:
        return 0.0
    t = (value - zero_at) / (full_at - zero_at)
    return max(0.0, min(1.0, t))


def score_account(row, as_of):
    spend, prior = float(row["trailing_90d_spend"]), float(row["trailing_90d_spend_prior"])
    velocity = (spend - prior) / prior if prior else 0.0
    utilization = float(row["active_users"]) / float(row["licensed_users"])
    burden = float(row["open_tickets"]) / (float(row["contract_value"]) / 100_000)
    qbr_age = (as_of - datetime.strptime(row["last_qbr_date"], "%Y-%m-%d").date()).days
    days_to_renewal = (datetime.strptime(row["renewal_date"], "%Y-%m-%d").date() - as_of).days

    signals = {
        "spend": (35 * linear(velocity, -0.40, 0.10), f"spend {velocity:+.0%} vs prior 90d"),
        "utilization": (25 * linear(utilization, 0.30, 0.85), f"utilization {utilization:.0%}"),
        "tickets": (20 * linear(burden, 4.0, 0.0), f"tickets {burden:.1f} per $100K"),
        "qbr": (20 * linear(qbr_age, 180, 45), f"qbr {qbr_age}d ago"),
    }
    base = sum(points for points, _ in signals.values())
    if days_to_renewal <= 60:
        multiplier = 1.5
    elif days_to_renewal <= 120:
        multiplier = 1.3
    elif days_to_renewal <= 180:
        multiplier = 1.15
    else:
        multiplier = 1.0
    top = max(signals.values(), key=lambda s: s[0])
    return {
        "id": row["account_id"],
        "risk": base * multiplier,
        "reason": top[1],
        "velocity": velocity,
        "utilization": utilization,
        "days_to_renewal": days_to_renewal,
    }


def queue_of(a):
    if a["risk"] >= 55:
        return "Act This Week"
    if a["risk"] < 30 and a["utilization"] >= 0.85 and a["velocity"] > 0.10:
        return "Expansion Candidates"
    if a["risk"] >= 35:
        return "Monitor"
    return "Stable"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("portfolio")
    parser.add_argument("--as-of", default=None)
    args = parser.parse_args()
    as_of = (datetime.strptime(args.as_of, "%Y-%m-%d").date()
             if args.as_of else date.today())

    with open(args.portfolio, newline="") as f:
        accounts = [score_account(row, as_of) for row in csv.DictReader(f)]
    accounts.sort(key=lambda a: a["risk"], reverse=True)

    queues = {"Act This Week": [], "Monitor": [], "Stable": [], "Expansion Candidates": []}
    for a in accounts:
        queues[queue_of(a)].append(a)

    for name in ["Act This Week", "Monitor", "Stable", "Expansion Candidates"]:
        print(f"## {name}\n")
        print("| account | risk | renewal in | reason |")
        print("|---|---|---|---|")
        for a in queues[name]:
            print(f"| {a['id']} | {a['risk']:.0f} | {a['days_to_renewal']}d | {a['reason']} |")
        print()

    print("## This Week\n")
    for a in queues["Act This Week"][:8]:
        print(f"- **{a['id']}** ({a['reason']}): open with the renewal owner; "
              f"bring the {a['reason'].split()[0]} number to the call.")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
