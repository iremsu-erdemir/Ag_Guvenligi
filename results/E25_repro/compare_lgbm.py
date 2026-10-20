"""E25: compare the reproduced E1 / LGBM / ALL26 / seed 0 record with the recorded one.
Criteria fixed in reports/E25_preflight.md §5 (before the run; same as E23 §2 / E24):
  confusion matrix, labels, counts, hashes, feature list: exact; numeric metrics and data_info floats: |diff| <= 1e-12.
Writes results/E25_repro/comparison.csv. Read-only on all earlier files."""
import csv
import json
import math

TOL = 1e-12
old = [json.loads(l) for l in open("results/E1/runs.jsonl", encoding="utf-8")]
old = [r for r in old if r["model"] == "LGBM" and r["feature_set"] == "ALL26" and r["seed"] == 0]
new = [json.loads(l) for l in open("results/E25_repro/E1/runs.jsonl", encoding="utf-8")]
assert len(old) == 1 and len(new) == 1, (len(old), len(new))
o, n = old[0], new[0]
rows = []


def cmp(field, a, b, criterion):
    if criterion == "exact":
        ok = a == b
        diff = "" if ok else "differs"
    else:
        if a is None or b is None or (isinstance(a, float) and math.isnan(a)):
            ok, diff = (a == b), ""
        else:
            d = abs(float(a) - float(b)); ok = d <= TOL; diff = repr(d)
    rows.append([field, json.dumps(a), json.dumps(b), diff, criterion, "PASS" if ok else "FAIL"])


cmp("model", o["model"], n["model"], "exact")
cmp("feature_set", o["feature_set"], n["feature_set"], "exact")
cmp("seed", o["seed"], n["seed"], "exact")
cmp("features", o["features"], n["features"], "exact")
cmp("config_hash", o["config_hash"], n["config_hash"], "exact")
cmp("row_ids_test_sha", o["row_ids_test_sha"], n["row_ids_test_sha"], "exact")
cmp("row_ids_test_sha == 245e102b7ed57453", "245e102b7ed57453", n["row_ids_test_sha"], "exact")
for k in ("n_train_before_os", "n_train_after_os", "n_test", "test_counts", "train_counts_after_os"):
    cmp(f"data_info.{k}", o["data_info"][k], n["data_info"][k], "exact")
cmp("data_info.test_feature_vectors_seen_in_train", o["data_info"]["test_feature_vectors_seen_in_train"],
    n["data_info"]["test_feature_vectors_seen_in_train"], "abs<=1e-12")
eo, en = o["eval"]["test_natural"], n["eval"]["test_natural"]
assert set(eo) == set(en), set(eo) ^ set(en)
for k in ("labels", "confusion_matrix", "n_test"):
    cmp(f"eval.{k}", eo[k], en[k], "exact")
for k in ("accuracy", "balanced_accuracy", "macro_precision", "macro_recall", "macro_f1", "weighted_f1", "mcc",
          "auc_ovr_macro", "repo_Acc", "repo_Prec", "repo_Rec", "repo_F1", "repo_Bacc", "repo_Mcc"):
    cmp(f"eval.{k}", eo[k], en[k], "abs<=1e-12")
for c in eo["per_class"]:
    for m in eo["per_class"][c]:
        crit = "exact" if m == "support" else "abs<=1e-12"
        cmp(f"eval.per_class.{c}.{m}", eo["per_class"][c][m], en["per_class"][c][m], crit)
if isinstance(eo.get("repo_per_class_acc"), dict):
    for c in eo["repo_per_class_acc"]:
        cmp(f"eval.repo_per_class_acc.{c}", eo["repo_per_class_acc"][c], en["repo_per_class_acc"][c], "abs<=1e-12")
rows.append(["time_fit_s (not compared)", json.dumps(o["time_fit_s"]), json.dumps(n["time_fit_s"]), "", "not compared", "INFO"])

with open("results/E25_repro/comparison.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, quoting=csv.QUOTE_ALL)
    w.writerow(["field", "recorded", "reproduced", "abs_diff", "criterion", "result"])
    w.writerows(rows)
from collections import Counter
print(Counter(r[5] for r in rows))
for r in rows:
    if r[5] == "FAIL":
        print("FAIL", r)
print("max numeric abs diff:", max((float(r[3]) for r in rows if r[3] not in ("", "differs")), default=0.0))
