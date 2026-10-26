"""Evaluation metrics.

``repo_metrics`` re-implements the formulas used in the XAI-IDS scripts
(external/XAI_NIDS/RoEduNet-SIMARGL2021/*_final.py): per-class one-vs-rest
TP/FP/FN/TN are summed over classes and the binary formulas are applied to the
pooled counts. Consequences (verified algebraically, see docs/code_audit.md):
  * Prec = Rec = F1 = micro-averaged accuracy (pooled FP == pooled FN);
  * "Acc" = (TP+TN)/(TP+TN+FP+FN) on pooled OvR counts = 1 - 2(1-acc)/K for K classes.
``standard_metrics`` reports the conventional multiclass metrics.
"""
from __future__ import annotations

import numpy as np
from sklearn.metrics import (accuracy_score, balanced_accuracy_score, confusion_matrix,
                             f1_score, matthews_corrcoef, precision_recall_fscore_support,
                             roc_auc_score)


def repo_metrics(y_true, y_pred, labels) -> dict:
    cm = confusion_matrix(y_true, y_pred, labels=labels).astype(np.float64)
    tp = np.diag(cm)
    fp = cm.sum(axis=0) - tp
    fn = cm.sum(axis=1) - tp
    tn = cm.sum() - (fp + fn + tp)
    TP, TN, FP, FN = tp.sum(), tn.sum(), fp.sum(), fn.sum()
    prec = TP / (TP + FP)
    rec = TP / (TP + FN)
    return {
        "repo_Acc": (TP + TN) / (TP + TN + FP + FN),
        "repo_Prec": prec,
        "repo_Rec": rec,
        "repo_F1": 2 * prec * rec / (prec + rec),
        "repo_Bacc": 0.5 * (TP / (TP + FN) + TN / (TN + FP)),
        "repo_Mcc": (TN * TP - FN * FP) / np.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN)),
        "repo_per_class_acc": {str(l): float((tp[i] + tn[i]) / cm.sum()) for i, l in enumerate(labels)},
    }


def standard_metrics(y_true, y_pred, proba, labels) -> dict:
    p, r, f, s = precision_recall_fscore_support(y_true, y_pred, labels=labels, zero_division=0)
    out = {
        "accuracy": accuracy_score(y_true, y_pred),
        "balanced_accuracy": balanced_accuracy_score(y_true, y_pred),
        "macro_precision": float(np.mean(p)),
        "macro_recall": float(np.mean(r)),
        "macro_f1": f1_score(y_true, y_pred, labels=labels, average="macro", zero_division=0),
        "weighted_f1": f1_score(y_true, y_pred, labels=labels, average="weighted", zero_division=0),
        "mcc": matthews_corrcoef(y_true, y_pred),
        "per_class": {str(l): {"precision": float(p[i]), "recall": float(r[i]),
                               "f1": float(f[i]), "support": int(s[i])}
                      for i, l in enumerate(labels)},
        "confusion_matrix": confusion_matrix(y_true, y_pred, labels=labels).tolist(),
        "labels": [str(l) for l in labels],
    }
    try:
        out["auc_ovr_macro"] = roc_auc_score(y_true, proba, multi_class="ovr",
                                             average="macro", labels=labels)
    except ValueError as e:  # e.g. a class missing from y_true
        out["auc_ovr_macro"] = None
        out["auc_error"] = str(e)
    return out


def all_metrics(y_true, y_pred, proba, labels) -> dict:
    return {**standard_metrics(y_true, y_pred, proba, labels),
            **repo_metrics(y_true, y_pred, labels)}
