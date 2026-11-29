# GapSound v2 results

AUROC (0.5 = chance) with 95% bootstrap CI; next-turn = top-1 accuracy.

## Load 50% of capacity

### Host attacker (slice = 1 tracer cycle, ~15 ms)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same-user: page overlap | 0.80 [0.78, 0.82] | 0.79 [0.77, 0.80] | 0.88 [0.86, 0.89] | 0.62 [0.60, 0.65] |
| same-user: page overlap, bg-subtracted | 0.89 [0.87, 0.90] | 0.89 [0.87, 0.90] | 0.96 [0.95, 0.96] | 0.62 [0.59, 0.65] |
| same-user: length | 0.44 [0.42, 0.47] | 0.44 [0.41, 0.46] | 0.43 [0.41, 0.46] | 0.43 [0.41, 0.46] |
| same-user: timing | 0.49 [0.46, 0.51] | 0.49 [0.47, 0.52] | 0.52 [0.50, 0.55] | 0.46 [0.44, 0.49] |
| same-user: timing proximity | 0.74 [0.72, 0.76] | 0.74 [0.72, 0.76] | 0.74 [0.72, 0.76] | 0.71 [0.69, 0.74] |
| same-user: baselines (LR) | 0.80 | 0.80 | 0.80 | 0.78 |
| same-user: baselines + page overlap (LR) | 0.85 | 0.84 | 0.89 | 0.78 |
| same-user: baselines + page overlap, bg-subtracted (LR) | 0.90 | 0.90 | 0.96 | 0.78 |
| same-app: page overlap | 0.62 [0.61, 0.63] | 0.61 [0.60, 0.62] | 0.50 [0.49, 0.51] | 0.51 [0.50, 0.52] |
| same-app: page overlap, bg-subtracted | 0.66 [0.66, 0.67] | 0.65 [0.64, 0.66] | 0.50 [0.49, 0.51] | 0.51 [0.50, 0.52] |
| same-app: length | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.55, 0.56] | 0.54 [0.53, 0.55] |
| same-app: timing | 0.50 [0.49, 0.51] | 0.50 [0.49, 0.51] | 0.53 [0.52, 0.54] | 0.51 [0.51, 0.52] |
| same-app: timing proximity | 0.52 [0.51, 0.53] | 0.52 [0.51, 0.52] | 0.52 [0.51, 0.52] | 0.52 [0.51, 0.53] |
| same-app: baselines (LR) | 0.54 | 0.54 | 0.55 | 0.54 |
| same-app: baselines + page overlap (LR) | 0.61 | 0.60 | 0.55 | 0.54 |
| same-app: baselines + page overlap, bg-subtracted (LR) | 0.64 | 0.63 | 0.55 | 0.54 |
| next-turn: page overlap acc | 0.32 | 0.28 | 0.32 | 0.04 |
| next-turn: page overlap, bg-subtracted acc | 0.53 | 0.50 | 0.62 | 0.03 |
| next-turn: timing proximity acc | 0.02 | 0.01 | 0.01 | 0.02 |
| next-turn: chance | 0.01 | 0.01 | 0.01 | 0.01 |
| mean pages per window (page overlap) | 1088 | 1141 | 1304 | 1906 |
| mean pages per window (page overlap, bg-subtracted) | 657 | 733 | 869 | 1481 |

### Host attacker (slice = 4 tracer cycles, ~62 ms)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same-user: page overlap | 0.80 [0.79, 0.82] | 0.79 [0.77, 0.81] | 0.90 [0.89, 0.91] | 0.63 [0.60, 0.65] |
| same-user: page overlap, bg-subtracted | 0.93 [0.92, 0.94] | 0.93 [0.92, 0.94] | 0.99 [0.99, 0.99] | 0.60 [0.58, 0.63] |
| same-user: length | 0.44 [0.42, 0.47] | 0.44 [0.41, 0.46] | 0.43 [0.41, 0.46] | 0.43 [0.41, 0.46] |
| same-user: timing | 0.49 [0.46, 0.51] | 0.49 [0.47, 0.52] | 0.52 [0.50, 0.55] | 0.46 [0.44, 0.49] |
| same-user: timing proximity | 0.74 [0.72, 0.76] | 0.74 [0.72, 0.76] | 0.74 [0.72, 0.76] | 0.71 [0.69, 0.74] |
| same-user: baselines (LR) | 0.80 | 0.80 | 0.80 | 0.78 |
| same-user: baselines + page overlap (LR) | 0.85 | 0.84 | 0.89 | 0.79 |
| same-user: baselines + page overlap, bg-subtracted (LR) | 0.95 | 0.94 | 0.99 | 0.78 |
| same-app: page overlap | 0.63 [0.62, 0.63] | 0.62 [0.62, 0.63] | 0.50 [0.49, 0.51] | 0.51 [0.50, 0.52] |
| same-app: page overlap, bg-subtracted | 0.62 [0.61, 0.62] | 0.61 [0.60, 0.62] | 0.50 [0.50, 0.51] | 0.51 [0.50, 0.52] |
| same-app: length | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.55, 0.56] | 0.54 [0.53, 0.55] |
| same-app: timing | 0.50 [0.49, 0.51] | 0.50 [0.49, 0.51] | 0.53 [0.52, 0.54] | 0.51 [0.51, 0.52] |
| same-app: timing proximity | 0.52 [0.51, 0.53] | 0.52 [0.51, 0.52] | 0.52 [0.51, 0.52] | 0.52 [0.51, 0.53] |
| same-app: baselines (LR) | 0.54 | 0.54 | 0.55 | 0.54 |
| same-app: baselines + page overlap (LR) | 0.61 | 0.61 | 0.55 | 0.54 |
| same-app: baselines + page overlap, bg-subtracted (LR) | 0.63 | 0.62 | 0.55 | 0.54 |
| next-turn: page overlap acc | 0.28 | 0.23 | 0.29 | 0.03 |
| next-turn: page overlap, bg-subtracted acc | 0.61 | 0.57 | 0.75 | 0.04 |
| next-turn: timing proximity acc | 0.02 | 0.01 | 0.01 | 0.02 |
| next-turn: chance | 0.01 | 0.01 | 0.01 | 0.01 |
| mean pages per window (page overlap) | 1149 | 1182 | 1354 | 1950 |
| mean pages per window (page overlap, bg-subtracted) | 453 | 534 | 627 | 1087 |

### Other-user attacker (cache-hit probe)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same_org: raw TTFT | 0.96 [0.87, 1.00] | 0.88 [0.76, 0.98] | 0.34 [0.19, 0.50] | 0.44 [0.26, 0.60] |
| same_org: normalized TTFT | 0.86 [0.76, 0.96] | 0.85 [0.74, 0.96] | 0.49 [0.31, 0.66] | 0.37 [0.20, 0.52] |
| cross_org: raw TTFT | 0.94 [0.84, 1.00] | 0.56 [0.39, 0.73] | 0.58 [0.42, 0.74] | 0.57 [0.41, 0.74] |
| cross_org: normalized TTFT | 0.92 [0.84, 0.98] | 0.48 [0.31, 0.64] | 0.48 [0.33, 0.64] | 0.57 [0.40, 0.74] |

### Network attacker (response stream), unpadded / padded

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| app (macro OvR) | 0.58 / 0.52 | 0.62 / 0.53 | 0.65 / 0.61 | 0.61 / 0.62 |
| long vs short | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |

### Cost

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| uncached prompt tokens | 90125 | 89997 | 117517 | 295437 |
| cache hit fraction | 0.69 | 0.70 | 0.60 | 0.00 |
| TTFT p50 s | 0.51 | 0.54 | 0.69 | 1.55 |
| TTFT p90 s | 0.96 | 1.05 | 1.28 | 4.72 |
| ITL mean ms | 43.69 | 44.52 | 54.22 | 79.90 |
| achieved req/s | 0.22 | 0.22 | 0.22 | 0.21 |
