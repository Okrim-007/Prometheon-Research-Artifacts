# Q-BS4-1 derived evidence: controls (build_bs4_derived.py 1.0.0)

Instrument: `bs4_verify.py@4449f33` (file SHA-256 87967177c050b8236dd84b83ed6b74209bfc47a2cafd0c55a68946c4e2e2b541; the only commit touching it).

| control | value | expected |
|---|---|---|
| offline checks | 27 | 27 |
| passing in G | 5 | 5 |
| passing in F (offline) | 27 | 27 |
| live VT-L1 passing in F | 2 | 2 |
| F total (record) | 29/29 | 29/29 |
| after C1 (derived = record = Table Y) | 6 = 6 | 6 |
| after C2 (derived = record = Table Y) | 10 = 10 | 10 |
| after C3 (derived = record = Table Y) | 12 = 12 | 12 |
| after C4 (derived = record = Table Y) | 13 = 13 | 13 |
| after C5 (derived = record = Table Y) | 20 = 20 | 20 |
| after C6 (derived = record = Table Y) | 20 = 20 | 20 |
| after C7 (derived = record = Table Y) | 22 = 22 | 22 |
| after C8 (derived = record = Table Y) | 27 = 27 | 27 |
| lines added / removed (corrections.json) | 33/32 | 33/32 |
| per-correction lines = Table Y | True | True |
| categories and criteria = Table Y | True | True |
| pass->fail regressions between stages | 0 | 0 |
| provenance chain G -> C1..C8 -> F (record digests = git blobs = G file) | True | True |
| corrections that made no check pass | C6 | (reported) |
