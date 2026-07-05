# Scoring Model

Risk is a weighted base score multiplied by renewal proximity. Renewal
proximity is a multiplier, not an additive term: an at-risk account 60 days
from renewal outranks a worse account 300 days out.

## Signals (base score, 0-100)

| Signal | Weight | Definition |
|---|---|---|
| Spend velocity | 35 | (trailing_90d_spend - prior) / prior. Full points at <= -40%, zero at >= +10%. |
| Utilization | 25 | active_users / licensed_users. Full points at <= 30%, zero at >= 85%. |
| Support burden | 20 | open_tickets per $100K contract value. Full points at >= 4.0, zero at 0. |
| Engagement | 20 | days since last_qbr_date. Full points at >= 180 days, zero at <= 45. |

Each signal maps linearly between its full-points and zero-points bounds.

## Renewal multiplier

| Days to renewal | Multiplier |
|---|---|
| <= 60 | 1.5 |
| 61-120 | 1.3 |
| 121-180 | 1.15 |
| > 180 | 1.0 |

## Queues

- **Act This Week**: risk >= 55, ranked by risk. The This Week action list draws the top 8 from this queue.
- **Expansion Candidates**: risk < 30, utilization >= 85%, spend velocity > +10%.
- **Monitor**: risk 35-54.
- **Stable**: everything else.

## Reason codes

The reason code names the single highest-contributing signal with its
computed value, for example `spend -55% vs prior 90d` or `utilization 24%`.
Generic labels like "low engagement" are prohibited.
