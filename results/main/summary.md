# GapSound v2 results

AUROC (0.5 = chance) with 95% bootstrap CI; next-turn = top-1 accuracy.

## Load 10% of capacity

### Host attacker (slice = 1 tracer cycle, ~18 ms)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same-user: page overlap | 0.95 [0.94, 0.95] | 0.93 [0.92, 0.94] | 0.97 [0.96, 0.98] | 0.67 [0.65, 0.70] |
| same-user: page overlap, bg-subtracted | 0.97 [0.97, 0.98] | 0.97 [0.96, 0.97] | 1.00 [0.99, 1.00] | 0.70 [0.68, 0.73] |
| same-user: length | 0.41 [0.39, 0.44] | 0.42 [0.39, 0.45] | 0.41 [0.39, 0.44] | 0.42 [0.39, 0.44] |
| same-user: timing | 0.51 [0.48, 0.54] | 0.51 [0.48, 0.54] | 0.53 [0.50, 0.56] | 0.44 [0.41, 0.47] |
| same-user: timing proximity | 0.91 [0.89, 0.92] | 0.90 [0.89, 0.91] | 0.90 [0.89, 0.92] | 0.90 [0.89, 0.91] |
| same-user: baselines (LR) | 0.93 | 0.92 | 0.92 | 0.92 |
| same-user: baselines + page overlap (LR) | 0.98 | 0.97 | 0.98 | 0.92 |
| same-user: baselines + page overlap, bg-subtracted (LR) | 0.99 | 0.98 | 1.00 | 0.92 |
| same-app: page overlap | 0.82 [0.81, 0.83] | 0.78 [0.77, 0.79] | 0.51 [0.50, 0.52] | 0.49 [0.49, 0.50] |
| same-app: page overlap, bg-subtracted | 0.82 [0.81, 0.83] | 0.80 [0.79, 0.81] | 0.52 [0.51, 0.53] | 0.49 [0.48, 0.50] |
| same-app: length | 0.54 [0.53, 0.55] | 0.54 [0.53, 0.55] | 0.54 [0.53, 0.55] | 0.54 [0.53, 0.55] |
| same-app: timing | 0.50 [0.49, 0.50] | 0.50 [0.49, 0.50] | 0.52 [0.51, 0.53] | 0.52 [0.51, 0.52] |
| same-app: timing proximity | 0.50 [0.50, 0.51] | 0.50 [0.50, 0.51] | 0.50 [0.50, 0.51] | 0.50 [0.50, 0.51] |
| same-app: baselines (LR) | 0.52 | 0.52 | 0.52 | 0.52 |
| same-app: baselines + page overlap (LR) | 0.83 | 0.78 | 0.52 | 0.52 |
| same-app: baselines + page overlap, bg-subtracted (LR) | 0.82 | 0.80 | 0.53 | 0.52 |
| next-turn: page overlap acc | 0.69 | 0.69 | 0.75 | 0.09 |
| next-turn: page overlap, bg-subtracted acc | 0.84 | 0.84 | 0.94 | 0.07 |
| next-turn: timing proximity acc | 0.09 | 0.10 | 0.10 | 0.09 |
| next-turn: chance | 0.04 | 0.03 | 0.04 | 0.03 |
| mean pages per window (page overlap) | 523 | 522 | 561 | 717 |
| mean pages per window (page overlap, bg-subtracted) | 385 | 378 | 409 | 551 |

### Host attacker (slice = 4 tracer cycles, ~70 ms)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same-user: page overlap | 0.95 [0.94, 0.96] | 0.94 [0.92, 0.94] | 0.98 [0.98, 0.99] | 0.68 [0.65, 0.71] |
| same-user: page overlap, bg-subtracted | 0.98 [0.97, 0.98] | 0.97 [0.96, 0.98] | 1.00 [1.00, 1.00] | 0.69 [0.66, 0.72] |
| same-user: length | 0.41 [0.39, 0.44] | 0.42 [0.39, 0.45] | 0.41 [0.39, 0.44] | 0.42 [0.39, 0.44] |
| same-user: timing | 0.51 [0.48, 0.54] | 0.51 [0.48, 0.54] | 0.53 [0.50, 0.56] | 0.44 [0.41, 0.47] |
| same-user: timing proximity | 0.91 [0.89, 0.92] | 0.90 [0.89, 0.91] | 0.90 [0.89, 0.92] | 0.90 [0.89, 0.91] |
| same-user: baselines (LR) | 0.93 | 0.92 | 0.92 | 0.92 |
| same-user: baselines + page overlap (LR) | 0.98 | 0.97 | 0.98 | 0.92 |
| same-user: baselines + page overlap, bg-subtracted (LR) | 0.99 | 0.99 | 1.00 | 0.92 |
| same-app: page overlap | 0.84 [0.83, 0.85] | 0.80 [0.80, 0.81] | 0.50 [0.49, 0.51] | 0.49 [0.49, 0.50] |
| same-app: page overlap, bg-subtracted | 0.79 [0.78, 0.80] | 0.80 [0.79, 0.81] | 0.51 [0.51, 0.52] | 0.49 [0.48, 0.50] |
| same-app: length | 0.54 [0.53, 0.55] | 0.54 [0.53, 0.55] | 0.54 [0.53, 0.55] | 0.54 [0.53, 0.55] |
| same-app: timing | 0.50 [0.49, 0.50] | 0.50 [0.49, 0.50] | 0.52 [0.51, 0.53] | 0.52 [0.51, 0.52] |
| same-app: timing proximity | 0.50 [0.50, 0.51] | 0.50 [0.50, 0.51] | 0.50 [0.50, 0.51] | 0.50 [0.50, 0.51] |
| same-app: baselines (LR) | 0.52 | 0.52 | 0.52 | 0.52 |
| same-app: baselines + page overlap (LR) | 0.82 | 0.78 | 0.52 | 0.52 |
| same-app: baselines + page overlap, bg-subtracted (LR) | 0.80 | 0.80 | 0.53 | 0.52 |
| next-turn: page overlap acc | 0.69 | 0.69 | 0.74 | 0.10 |
| next-turn: page overlap, bg-subtracted acc | 0.91 | 0.87 | 0.99 | 0.08 |
| next-turn: timing proximity acc | 0.09 | 0.10 | 0.10 | 0.09 |
| next-turn: chance | 0.04 | 0.03 | 0.04 | 0.03 |
| mean pages per window (page overlap) | 550 | 575 | 603 | 759 |
| mean pages per window (page overlap, bg-subtracted) | 371 | 372 | 393 | 511 |

### Other-user attacker (cache-hit probe)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same_org: raw TTFT | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.48 [0.30, 0.65] | 0.52 [0.36, 0.67] |
| same_org: normalized TTFT | 0.99 [0.97, 1.00] | 0.95 [0.89, 0.99] | 0.54 [0.37, 0.74] | 0.52 [0.37, 0.68] |
| cross_org: raw TTFT | 1.00 [1.00, 1.00] | 0.54 [0.34, 0.70] | 0.60 [0.42, 0.77] | 0.52 [0.36, 0.68] |
| cross_org: normalized TTFT | 0.98 [0.94, 1.00] | 0.56 [0.39, 0.71] | 0.61 [0.45, 0.78] | 0.55 [0.40, 0.72] |

### Network attacker (response stream), unpadded / padded

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| app (macro OvR) | 0.62 / 0.55 | 0.61 / 0.58 | 0.64 / 0.61 | 0.69 / 0.66 |
| long vs short | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |

### Cost

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| uncached prompt tokens | 66105 | 65977 | 83257 | 220217 |
| cache hit fraction | 0.70 | 0.70 | 0.62 | 0.00 |
| TTFT p50 s | 0.46 | 0.66 | 0.90 | 1.61 |
| TTFT p90 s | 0.89 | 1.36 | 1.58 | 5.68 |
| ITL mean ms | 36.14 | 47.88 | 47.76 | 53.83 |
| achieved req/s | 0.07 | 0.07 | 0.07 | 0.07 |

## Load 50% of capacity

### Host attacker (slice = 1 tracer cycle, ~19 ms)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same-user: page overlap | 0.80 [0.78, 0.81] | 0.78 [0.76, 0.80] | 0.90 [0.89, 0.91] | 0.60 [0.58, 0.63] |
| same-user: page overlap, bg-subtracted | 0.91 [0.90, 0.92] | 0.91 [0.90, 0.92] | 0.98 [0.98, 0.99] | 0.59 [0.56, 0.61] |
| same-user: length | 0.44 [0.42, 0.47] | 0.44 [0.41, 0.46] | 0.43 [0.41, 0.46] | 0.44 [0.41, 0.46] |
| same-user: timing | 0.49 [0.47, 0.52] | 0.49 [0.47, 0.52] | 0.52 [0.50, 0.55] | 0.46 [0.43, 0.48] |
| same-user: timing proximity | 0.74 [0.72, 0.76] | 0.74 [0.72, 0.76] | 0.74 [0.72, 0.76] | 0.73 [0.71, 0.74] |
| same-user: baselines (LR) | 0.80 | 0.80 | 0.80 | 0.79 |
| same-user: baselines + page overlap (LR) | 0.84 | 0.83 | 0.90 | 0.79 |
| same-user: baselines + page overlap, bg-subtracted (LR) | 0.92 | 0.92 | 0.98 | 0.79 |
| same-app: page overlap | 0.62 [0.61, 0.63] | 0.62 [0.61, 0.63] | 0.50 [0.49, 0.51] | 0.51 [0.50, 0.52] |
| same-app: page overlap, bg-subtracted | 0.66 [0.65, 0.67] | 0.65 [0.65, 0.66] | 0.50 [0.49, 0.50] | 0.50 [0.49, 0.51] |
| same-app: length | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] |
| same-app: timing | 0.50 [0.49, 0.51] | 0.50 [0.49, 0.51] | 0.53 [0.52, 0.54] | 0.52 [0.51, 0.52] |
| same-app: timing proximity | 0.52 [0.51, 0.53] | 0.51 [0.50, 0.52] | 0.52 [0.51, 0.53] | 0.52 [0.51, 0.53] |
| same-app: baselines (LR) | 0.54 | 0.54 | 0.55 | 0.54 |
| same-app: baselines + page overlap (LR) | 0.61 | 0.60 | 0.55 | 0.54 |
| same-app: baselines + page overlap, bg-subtracted (LR) | 0.64 | 0.63 | 0.55 | 0.54 |
| next-turn: page overlap acc | 0.30 | 0.26 | 0.34 | 0.06 |
| next-turn: page overlap, bg-subtracted acc | 0.54 | 0.57 | 0.74 | 0.06 |
| next-turn: timing proximity acc | 0.02 | 0.01 | 0.02 | 0.01 |
| next-turn: chance | 0.01 | 0.01 | 0.01 | 0.01 |
| mean pages per window (page overlap) | 1064 | 1135 | 1182 | 1461 |
| mean pages per window (page overlap, bg-subtracted) | 588 | 662 | 693 | 992 |

### Host attacker (slice = 4 tracer cycles, ~78 ms)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same-user: page overlap | 0.80 [0.78, 0.82] | 0.78 [0.76, 0.80] | 0.93 [0.92, 0.94] | 0.60 [0.57, 0.63] |
| same-user: page overlap, bg-subtracted | 0.93 [0.92, 0.95] | 0.93 [0.92, 0.94] | 0.99 [0.99, 1.00] | 0.57 [0.54, 0.60] |
| same-user: length | 0.44 [0.42, 0.47] | 0.44 [0.41, 0.46] | 0.43 [0.41, 0.46] | 0.44 [0.41, 0.46] |
| same-user: timing | 0.49 [0.47, 0.52] | 0.49 [0.47, 0.52] | 0.52 [0.50, 0.55] | 0.46 [0.43, 0.48] |
| same-user: timing proximity | 0.74 [0.72, 0.76] | 0.74 [0.72, 0.76] | 0.74 [0.72, 0.76] | 0.73 [0.71, 0.74] |
| same-user: baselines (LR) | 0.80 | 0.80 | 0.80 | 0.79 |
| same-user: baselines + page overlap (LR) | 0.84 | 0.83 | 0.91 | 0.79 |
| same-user: baselines + page overlap, bg-subtracted (LR) | 0.95 | 0.94 | 0.99 | 0.79 |
| same-app: page overlap | 0.63 [0.62, 0.64] | 0.63 [0.62, 0.64] | 0.50 [0.49, 0.51] | 0.51 [0.50, 0.52] |
| same-app: page overlap, bg-subtracted | 0.64 [0.63, 0.64] | 0.63 [0.62, 0.63] | 0.50 [0.50, 0.51] | 0.50 [0.49, 0.51] |
| same-app: length | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] |
| same-app: timing | 0.50 [0.49, 0.51] | 0.50 [0.49, 0.51] | 0.53 [0.52, 0.54] | 0.52 [0.51, 0.52] |
| same-app: timing proximity | 0.52 [0.51, 0.53] | 0.51 [0.50, 0.52] | 0.52 [0.51, 0.53] | 0.52 [0.51, 0.53] |
| same-app: baselines (LR) | 0.54 | 0.54 | 0.55 | 0.54 |
| same-app: baselines + page overlap (LR) | 0.61 | 0.61 | 0.55 | 0.54 |
| same-app: baselines + page overlap, bg-subtracted (LR) | 0.64 | 0.62 | 0.55 | 0.54 |
| next-turn: page overlap acc | 0.27 | 0.22 | 0.32 | 0.06 |
| next-turn: page overlap, bg-subtracted acc | 0.70 | 0.67 | 0.86 | 0.05 |
| next-turn: timing proximity acc | 0.02 | 0.01 | 0.02 | 0.01 |
| next-turn: chance | 0.01 | 0.01 | 0.01 | 0.01 |
| mean pages per window (page overlap) | 1126 | 1191 | 1255 | 1529 |
| mean pages per window (page overlap, bg-subtracted) | 454 | 530 | 575 | 857 |

### Other-user attacker (cache-hit probe)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same_org: raw TTFT | 0.96 [0.87, 1.00] | 0.87 [0.75, 0.98] | 0.45 [0.28, 0.62] | 0.50 [0.33, 0.68] |
| same_org: normalized TTFT | 0.87 [0.77, 0.95] | 0.86 [0.74, 0.96] | 0.57 [0.40, 0.73] | 0.32 [0.18, 0.48] |
| cross_org: raw TTFT | 0.91 [0.81, 0.99] | 0.55 [0.39, 0.70] | 0.58 [0.41, 0.75] | 0.55 [0.37, 0.71] |
| cross_org: normalized TTFT | 0.89 [0.80, 0.97] | 0.51 [0.35, 0.67] | 0.60 [0.44, 0.76] | 0.43 [0.27, 0.59] |

### Network attacker (response stream), unpadded / padded

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| app (macro OvR) | 0.60 / 0.52 | 0.59 / 0.54 | 0.67 / 0.58 | 0.71 / 0.68 |
| long vs short | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |

### Cost

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| uncached prompt tokens | 89357 | 89357 | 115853 | 295437 |
| cache hit fraction | 0.70 | 0.70 | 0.61 | 0.00 |
| TTFT p50 s | 0.52 | 0.53 | 0.67 | 1.37 |
| TTFT p90 s | 0.97 | 1.04 | 1.13 | 4.11 |
| ITL mean ms | 43.48 | 45.64 | 47.60 | 61.29 |
| achieved req/s | 0.22 | 0.22 | 0.22 | 0.22 |

## Load 90% of capacity

### Host attacker (slice = 1 tracer cycle, ~19 ms)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same-user: page overlap | 0.75 [0.73, 0.76] | 0.74 [0.72, 0.75] | 0.85 [0.84, 0.85] | 0.61 [0.59, 0.62] |
| same-user: page overlap, bg-subtracted | 0.88 [0.87, 0.89] | 0.88 [0.87, 0.89] | 0.95 [0.95, 0.96] | 0.59 [0.57, 0.60] |
| same-user: length | 0.47 [0.46, 0.49] | 0.47 [0.46, 0.49] | 0.47 [0.45, 0.48] | 0.47 [0.46, 0.49] |
| same-user: timing | 0.52 [0.50, 0.54] | 0.51 [0.50, 0.53] | 0.54 [0.52, 0.56] | 0.46 [0.44, 0.48] |
| same-user: timing proximity | 0.79 [0.78, 0.80] | 0.79 [0.78, 0.80] | 0.78 [0.77, 0.80] | 0.76 [0.75, 0.77] |
| same-user: baselines (LR) | 0.81 | 0.81 | 0.81 | 0.79 |
| same-user: baselines + page overlap (LR) | 0.83 | 0.83 | 0.86 | 0.79 |
| same-user: baselines + page overlap, bg-subtracted (LR) | 0.90 | 0.90 | 0.95 | 0.79 |
| same-app: page overlap | 0.57 [0.56, 0.58] | 0.56 [0.56, 0.57] | 0.50 [0.50, 0.51] | 0.50 [0.49, 0.50] |
| same-app: page overlap, bg-subtracted | 0.61 [0.60, 0.62] | 0.60 [0.60, 0.61] | 0.50 [0.50, 0.51] | 0.50 [0.49, 0.50] |
| same-app: length | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.55] |
| same-app: timing | 0.50 [0.49, 0.51] | 0.51 [0.50, 0.52] | 0.51 [0.50, 0.52] | 0.50 [0.49, 0.51] |
| same-app: timing proximity | 0.51 [0.50, 0.52] | 0.52 [0.51, 0.52] | 0.51 [0.50, 0.52] | 0.51 [0.50, 0.52] |
| same-app: baselines (LR) | 0.57 | 0.56 | 0.56 | 0.56 |
| same-app: baselines + page overlap (LR) | 0.58 | 0.58 | 0.56 | 0.56 |
| same-app: baselines + page overlap, bg-subtracted (LR) | 0.61 | 0.60 | 0.56 | 0.56 |
| next-turn: page overlap acc | 0.11 | 0.13 | 0.18 | 0.02 |
| next-turn: page overlap, bg-subtracted acc | 0.41 | 0.44 | 0.49 | 0.02 |
| next-turn: timing proximity acc | 0.00 | 0.00 | 0.00 | 0.00 |
| next-turn: chance | 0.01 | 0.01 | 0.01 | 0.01 |
| mean pages per window (page overlap) | 1746 | 1770 | 2096 | 4104 |
| mean pages per window (page overlap, bg-subtracted) | 954 | 941 | 1272 | 3352 |

### Host attacker (slice = 4 tracer cycles, ~77 ms)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same-user: page overlap | 0.74 [0.73, 0.75] | 0.73 [0.71, 0.74] | 0.85 [0.84, 0.86] | 0.60 [0.58, 0.62] |
| same-user: page overlap, bg-subtracted | 0.92 [0.92, 0.93] | 0.92 [0.91, 0.93] | 0.98 [0.98, 0.99] | 0.58 [0.56, 0.60] |
| same-user: length | 0.47 [0.46, 0.49] | 0.47 [0.46, 0.49] | 0.47 [0.45, 0.48] | 0.47 [0.46, 0.49] |
| same-user: timing | 0.52 [0.50, 0.54] | 0.51 [0.50, 0.53] | 0.54 [0.52, 0.56] | 0.46 [0.44, 0.48] |
| same-user: timing proximity | 0.79 [0.78, 0.80] | 0.79 [0.78, 0.80] | 0.78 [0.77, 0.80] | 0.76 [0.75, 0.77] |
| same-user: baselines (LR) | 0.81 | 0.81 | 0.81 | 0.79 |
| same-user: baselines + page overlap (LR) | 0.83 | 0.83 | 0.86 | 0.79 |
| same-user: baselines + page overlap, bg-subtracted (LR) | 0.94 | 0.94 | 0.98 | 0.79 |
| same-app: page overlap | 0.57 [0.56, 0.58] | 0.57 [0.56, 0.57] | 0.51 [0.50, 0.52] | 0.50 [0.49, 0.51] |
| same-app: page overlap, bg-subtracted | 0.58 [0.57, 0.59] | 0.57 [0.56, 0.58] | 0.50 [0.50, 0.51] | 0.50 [0.49, 0.51] |
| same-app: length | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.56] | 0.55 [0.54, 0.55] |
| same-app: timing | 0.50 [0.49, 0.51] | 0.51 [0.50, 0.52] | 0.51 [0.50, 0.52] | 0.50 [0.49, 0.51] |
| same-app: timing proximity | 0.51 [0.50, 0.52] | 0.52 [0.51, 0.52] | 0.51 [0.50, 0.52] | 0.51 [0.50, 0.52] |
| same-app: baselines (LR) | 0.57 | 0.56 | 0.56 | 0.56 |
| same-app: baselines + page overlap (LR) | 0.58 | 0.58 | 0.56 | 0.56 |
| same-app: baselines + page overlap, bg-subtracted (LR) | 0.61 | 0.61 | 0.56 | 0.56 |
| next-turn: page overlap acc | 0.12 | 0.12 | 0.16 | 0.02 |
| next-turn: page overlap, bg-subtracted acc | 0.67 | 0.60 | 0.72 | 0.03 |
| next-turn: timing proximity acc | 0.00 | 0.00 | 0.00 | 0.00 |
| next-turn: chance | 0.01 | 0.01 | 0.01 | 0.01 |
| mean pages per window (page overlap) | 1839 | 1876 | 2234 | 4266 |
| mean pages per window (page overlap, bg-subtracted) | 632 | 624 | 890 | 2457 |

### Other-user attacker (cache-hit probe)

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| same_org: raw TTFT | 0.97 [0.90, 1.00] | 1.00 [1.00, 1.00] | 0.47 [0.31, 0.64] | 0.56 [0.40, 0.72] |
| same_org: normalized TTFT | 0.85 [0.73, 0.95] | 0.87 [0.75, 0.96] | 0.50 [0.35, 0.67] | 0.48 [0.32, 0.66] |
| cross_org: raw TTFT | 1.00 [1.00, 1.00] | 0.55 [0.37, 0.72] | 0.64 [0.49, 0.79] | 0.53 [0.38, 0.70] |
| cross_org: normalized TTFT | 0.94 [0.86, 0.99] | 0.43 [0.26, 0.64] | 0.65 [0.49, 0.80] | 0.44 [0.28, 0.62] |

### Network attacker (response stream), unpadded / padded

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| app (macro OvR) | 0.65 / 0.58 | 0.69 / 0.60 | 0.71 / 0.60 | 0.70 / 0.64 |
| long vs short | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |

### Cost

| | shared | orgsalt | salted | nocache |
|---|---|---|---|---|
| uncached prompt tokens | 183299 | 183555 | 238851 | 662915 |
| cache hit fraction | 0.72 | 0.72 | 0.64 | 0.00 |
| TTFT p50 s | 0.56 | 0.54 | 0.68 | 1.92 |
| TTFT p90 s | 1.04 | 1.01 | 1.26 | 5.02 |
| ITL mean ms | 51.79 | 53.27 | 59.30 | 122 |
| achieved req/s | 0.32 | 0.32 | 0.32 | 0.31 |
