# P011 retention curve

2026-11-16 follow-up after analysis of the first 35 runs.

Status: complete. Original K=5,598 partitions; E3 NLL in nats/token.
Published r50 check: passed.

| Tag | Target | K | Raw retention | Cleaned retention | Raw stories | Cleaned stories |
|---|---:|---:|---:|---:|---:|---:|
| r50 | 0.5 | 5598 | 0.500047888901523 | 0.5067248815597537 | 2119489 | 2091561 |
| r75 | 0.75 | 8222 | 0.7500166313672777 | 0.760031383258724 | 2119489 | 2091561 |
| r90 | 0.9 | 12087 | 0.9000244870343748 | 0.9120422497837739 | 2119489 | 2091561 |

| Tag | Split | Stories | Tokens |
|---|---|---:|---:|
| r50 | train | 2091561 | 461085433 |
| r50 | train_random_s661 | 1059846 | 210432893 |
| r50 | train_random_s662 | 1059846 | 210456131 |
| r50 | train_random_s663 | 1059846 | 210446600 |
| r50 | train_random_s664 | 1059846 | 210446046 |
| r50 | train_random_s665 | 1059846 | 210456587 |
| r50 | train_topk | 1059846 | 209767037 |
| r75 | train | 2091561 | 461085433 |
| r75 | train_random_r75_s661 | 1589652 | 335725690 |
| r75 | train_random_r75_s662 | 1589652 | 335727652 |
| r75 | train_random_r75_s663 | 1589652 | 335707912 |
| r75 | train_random_r75_s664 | 1589652 | 335686583 |
| r75 | train_random_r75_s665 | 1589652 | 335732485 |
| r75 | train_topk_r75 | 1589652 | 335255761 |
| r90 | train | 2091561 | 461085433 |
| r90 | train_random_r90_s661 | 1907592 | 414518089 |
| r90 | train_random_r90_s662 | 1907592 | 414514906 |
| r90 | train_random_r90_s663 | 1907592 | 414545756 |
| r90 | train_random_r90_s664 | 1907592 | 414528270 |
| r90 | train_random_r90_s665 | 1907592 | 414540383 |
| r90 | train_topk_r90 | 1907592 | 414250767 |

| Cutoff | Metric | Pairs | Mean | 95% CI | 90% CI | Equivalent | Holm p |
|---|---|---:|---:|---|---|---|---|
| r50 | overall | 5/5 | 0.12652487689554884 | [0.12270667187938421, 0.13034308191171345] | [0.12359313224192386, 0.1294566215491738] | False | outside family |
| r50 | common_only | 5/5 | -0.007661794236762542 | [-0.011173012847570343, -0.00415057562595474] | [-0.010357824530150123, -0.004965763943374961] | True | outside family |
| r50 | rare_containing | 5/5 | 0.24793891042672972 | [0.24369575919774303, 0.2521820616557164] | [0.24468087795402618, 0.2511969428994333] | False | outside family |
| r75 | overall | 5/5 | 0.037022544703504814 | [0.03374421956342274, 0.04030086984358689] | [0.03450533775374957, 0.03953975165326006] | False | 1.2331861315400207e-05 |
| r75 | common_only | 5/5 | -0.005994857149628441 | [-0.00781697894908822, -0.004172735350168662] | [-0.007393942798828526, -0.004595771500428356] | True | outside family |
| r75 | rare_containing | 5/5 | 0.0759453361765757 | [0.07122584747146032, 0.08066482488169108] | [0.07232155596558955, 0.07956911638756185] | False | outside family |
| r90 | overall | 5/5 | 0.008069979833493779 | [0.004614310978935266, 0.011525648688052292] | [0.005416602488338302, 0.010723357178649256] | True | 0.0029168914140320044 |
| r90 | common_only | 5/5 | -0.004153248190385828 | [-0.0067019629003397165, -0.0016045334804319395] | [-0.0061102360139544, -0.002196260366817256] | True | outside family |
| r90 | rare_containing | 5/5 | 0.019129884520425567 | [0.014758197323845125, 0.02350157171700601] | [0.01577315786179011, 0.022486611179061023] | True | outside family |

Equivalence: 90% paired-t CI strictly inside ±0.03; pointwise TOST. Holm family contains exactly r75/overall and r90/overall.

| Adjacent paired difference | Metric | Pairs | Mean | 95% CI |
|---|---|---:|---:|---|
| delta(r75) - delta(r50) | overall | 5/5 | -0.08950233219204402 | [-0.09381194044505911, -0.08519272393902894] |
| delta(r75) - delta(r50) | common_only | 5/5 | 0.0016669370871341016 | [-0.0018052608021956208, 0.005139134976463824] |
| delta(r75) - delta(r50) | rare_containing | 5/5 | -0.17199357425015402 | [-0.17753674189297128, -0.16645040660733676] |
| delta(r90) - delta(r75) | overall | 5/5 | -0.028952564870011032 | [-0.03416691050051604, -0.023738219239506027] |
| delta(r90) - delta(r75) | common_only | 5/5 | 0.0018416089592426133 | [-0.0018264394711872635, 0.00550965738967249] |
| delta(r90) - delta(r75) | rare_containing | 5/5 | -0.05681545165615014 | [-0.06366544077263514, -0.049965462539665134] |

Total training wall time unavailable unless explicitly recorded as training_wall_seconds; session_elapsed_seconds covers only the final session.

Per-seed differences are in contrasts.csv, adjacent.csv and summary.json.
