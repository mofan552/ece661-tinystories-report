"""Extract the single near-dup pair and short-story counts (S25 near-dup README support)."""
import csv
import glob
import json
import sys

import numpy as np
from tools.aggregate.near_dup import shingles, words

root, out = sys.argv[1], sys.argv[2]
P = root + "/data/processed/"
pairs = []
for f in sorted(glob.glob(root + "/runs/eval-20261207-near-dup/pairs/shard_*.npz")):
    z = np.load(f)
    pairs += list(zip(z["train_id"].tolist(), z["val_id"].tolist(), z["jaccard"].tolist()))
want = {t for t, _, _ in pairs} | {v for _, v, _ in pairs}
texts = {}
for name in ("stories_val.jsonl", "stories_train.jsonl"):
    with open(P + name) as fh:
        for line in fh:
            row = json.loads(line)
            if row["id"] in want:
                texts[row["id"]] = row["text"]
with open(out + "/near_dup_pairs.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["val_id", "train_id", "jaccard", "val_words", "train_words", "val_shingles", "train_shingles", "val_text", "train_text"])
    for t, v, j in pairs:
        w.writerow([v, t, j, len(words(texts[v])), len(words(texts[t])), len(shingles(texts[v])), len(shingles(texts[t])), texts[v], texts[t]])
sizes = []
with open(P + "stories_val.jsonl") as fh:
    for line in fh:
        sizes.append(len(shingles(json.loads(line)["text"])))
sizes = np.array(sizes)
stats = {"n_val": int(len(sizes)), "lt15": int((sizes < 15).sum()), "lt45": int((sizes < 45).sum()),
         "median": float(np.median(sizes)), "p10": float(np.percentile(sizes, 10))}
json.dump(stats, open(out + "/val_shingle_sizes.json", "w"), indent=1)
print(stats)
