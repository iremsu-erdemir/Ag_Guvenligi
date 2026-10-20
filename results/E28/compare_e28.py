"""E28: compare the reproduced E8 cell (fold 03-19, LGBM, ALL26_M5_SRC, seed 0) with the recorded one.
Criteria fixed in reports/E28_protocol_and_selection_design.md §5 before the run:
exact for confusion matrix, labels, classes, supports, n_predicted, n_train_fit, hashes, features, folds.json entry;
|diff| <= 1e-12 for macro-F1, balanced accuracy, MCC, accuracy and per-class precision/recall/F1.
Writes results/E28/comparison.csv (read-only on all earlier files)."""
import csv
import json

TOL = 1e-12
key = lambda r: (r["fold"], r["model"], r["feature_set"], r["seed"])
T = ("03-19", "LGBM", "ALL26_M5_SRC", 0)
old = [r for r in map(json.loads, open("results/E8/fold/runs.jsonl", encoding="utf-8")) if key(r) == T]
new = list(map(json.loads, open("results/E28/run/runs.jsonl", encoding="utf-8")))
assert len(old) == 1 and len(new) == 1 and key(new[0]) == T, (len(old), len(new))
o, n = old[0], new[0]
rows = []


def cmp(field, a, b, crit):
    if crit == "exact":
        ok, d = a == b, ("" if a == b else "differs")
    else:
        dd = abs(float(a) - float(b)); ok, d = dd <= TOL, repr(dd)
    rows.append([field, json.dumps(a), json.dumps(b), d, crit, "PASS" if ok else "FAIL"])


for k in ("fold", "model", "feature_set", "seed", "features", "config_hash", "test_rows_sha", "n_train_fit"):
    cmp(k, o[k], n[k], "exact")
cmp("test_rows_sha == e01d4be744163237", "e01d4be744163237", n["test_rows_sha"], "exact")
eo, en = o["eval"], n["eval"]
assert set(eo) == set(en), set(eo) ^ set(en)
for k in ("n_classes_in_test", "classes_in_test", "confusion_matrix", "labels"):
    cmp(f"eval.{k}", eo[k], en[k], "exact")
for k in ("macro_f1_present_classes", "balanced_accuracy_present_classes", "mcc", "accuracy"):
    cmp(f"eval.{k}", eo[k], en[k], "abs<=1e-12")
for c in eo["per_class"]:
    assert set(eo["per_class"][c]) == set(en["per_class"][c])
    for m, v in eo["per_class"][c].items():
        cmp(f"eval.per_class.{c}.{m}", v, en["per_class"][c][m], "exact" if m in ("support", "n_predicted") else "abs<=1e-12")
fo = [f for f in json.load(open("results/E8/fold/folds.json", encoding="utf-8")) if f["fold"] == "03-19"][0]
fn = [f for f in json.load(open("results/E28/run/folds.json", encoding="utf-8")) if f["fold"] == "03-19"][0]
cmp("folds.json[03-19]", fo, fn, "exact")
allo = json.load(open("results/E8/fold/folds.json", encoding="utf-8"))
alln = json.load(open("results/E28/run/folds.json", encoding="utf-8"))
cmp("folds.json (all 6 folds)", allo, alln, "exact")
rows.append(["time_s (not compared)", json.dumps(o["time_s"]), json.dumps(n["time_s"]), "", "not compared", "INFO"])
with open("results/E28/comparison.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, quoting=csv.QUOTE_ALL)
    w.writerow(["field", "recorded", "reproduced", "abs_diff", "criterion", "result"]); w.writerows(rows)
from collections import Counter
print(Counter(r[5] for r in rows))
for r in rows:
    if r[5] == "FAIL":
        print("FAIL", r[0], r[1][:120], r[2][:120])
print("max numeric abs diff:", max((float(r[3]) for r in rows if r[3] not in ("", "differs")), default=0.0))
