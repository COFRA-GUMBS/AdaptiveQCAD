# -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 14:31:05 2025

@author: DRIIC
"""

import numpy as np
import pandas as pd
from kneed import KneeLocator
import matplotlib.pyplot as plt
from sklearn import metrics
from sklearn.metrics import confusion_matrix,precision_score,auc,recall_score, precision_recall_curve, average_precision_score, roc_auc_score, f1_score,precision_score,recall_score
idx = 2
df = pd.read_csv(f"kmean_score_on_hepatitis.csv") 
#df = pd.read_csv(f"kmean_score_on_1to5_synth64SynDataSetClusterize{idx}.csv")
#df = pd.read_csv("QCAD_score_synth64gasEmission.csv")
sample_value = (df["ground_truth"]== 1).sum() 
s_num = pd.to_numeric(df["raw_anomaly_score"], errors="coerce")
s = s_num.dropna().to_numpy()
if s.size < 2:
    raise RuntimeError("Pas assez de scores valides.")

s_sorted = np.sort(s)


idx_top = df["anomaly_score"].nlargest(sample_value).index
df["anomaly_topX"] = 0
df.loc[idx_top, "anomaly_topX"] = 1
df["anomaly_topX"] = df["anomaly_topX"].astype(int)






x = np.arange(len(s_sorted))
kl = KneeLocator(x, s_sorted, curve="convex", direction="increasing", online=True)
def relmax_threshold(arr):
    rel = (arr[1:] - arr[:-1]) / np.maximum(arr[:-1], 1e-12)
    j = int(np.argmax(rel))
    i_star = j                    # index avant la rupture
    thr = float(arr[i_star + 1])  # seuil = point juste après la rupture
    return i_star, thr, float(rel[j])

knee_idx = int(kl.knee)
tail = s_sorted[knee_idx:]
j, thr, rel_val = relmax_threshold(tail)
i_star = knee_idx + j
# Marquage binaire sur les scores d'origine (non triés)
df["pred_relmax"] = (s_num >= thr).astype(int).fillna(0)

M_hat = int(df["pred_relmax"].sum())
print(f"dataset {idx} QCAD | knee={knee_idx} | tail={len(tail)} | seuil={thr:.6f} | anomalies={M_hat} | rel_jump={rel_val:.6f}")


plt.figure(figsize=(8, 6));
plt.grid(True)
plt.plot(kl.x_normalized, kl.y_normalized, label='normalized curve');
plt.plot(kl.x_difference, kl.y_difference, label='difference curve');
colors = [ 'g']
for k, c in zip([kl.norm_knee, kl.norm_knee], [ 'g']):
    plt.vlines(k, 0, 1, linestyles='--', colors=c, label='knee/elbow threshold');
plt.legend()
plt.title("Knee/Elbow change detection")



plt.show()
confusion_matrix = metrics.confusion_matrix(df['ground_truth'], df["pred_relmax"])
print(confusion_matrix)
print(f"knee-T = {2000-knee_idx}, kneed+relative jump = {M_hat}")
y_pred = df["pred_relmax"].astype(int).values
y_true = df["ground_truth"].astype(int).values
precision, recall, thresholds = precision_recall_curve(y_true, df["anomaly_score"], pos_label=1) #to calculate pr auc, prend uniquement des scores continu pour y_pred
my_pr_auc = auc(recall, precision) #pr auc
f1 = f1_score(y_true, y_pred, average='binary', pos_label=1)
roc = roc_auc_score(y_true, y_pred)
TempDataSet = df[["ground_truth","anomaly_score"]]
sample_value =  (df["ground_truth"]== 1).sum()  
P_TempDataSet = TempDataSet.sort_values(by=['anomaly_score'], ascending=[False]).head(M_hat)
prec = precision_score(y_true, y_pred, average='binary', pos_label=1)
rec  = recall_score(y_true, y_pred,   average='binary', pos_label=1)    
TP_value = (P_TempDataSet["ground_truth"]== 1).sum()
print(sample_value) 
P_at_n_value = TP_value/sample_value
print({"PR_AUC": my_pr_auc, "ROC_AUC": roc, "p@n":P_at_n_value, "precision": prec, "recall": rec, "f1_score":f1})


#relative deviation (tail) vs score 
eps = 1e-12
if knee_idx < len(s_sorted) - 1 and len(tail) >= 2:
    base_tail = s_sorted[knee_idx:-1]  # s_i dans la tail
    rel_tail  = (s_sorted[knee_idx+1:] - s_sorted[knee_idx:-1]) / np.maximum(s_sorted[knee_idx:-1], eps)

    plt.figure(figsize=(7,4))
    plt.scatter(base_tail, rel_tail, s=14, alpha=0.85)
    plt.title("relative deviation (tail) vs score, gasEmission")
    plt.xlabel("score (triéw)")
    plt.ylabel("deviation relative des scores")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
else:
    print("[TAIL-PLOT] tail trop courte pour tracer la déviation relative.")
    

op_prec = precision_score(y_true, df["pred_relmax"].values)
op_rec  = recall_score(y_true, df["pred_relmax"].values)
print(f"size of recall/precision {len(precision)}")
plt.figure(figsize=(7,4))
plt.step(recall, precision, where="post", label=f"PR curve")
plt.scatter(op_rec, op_prec, s=40, zorder=3, label="operating point")
plt.xlim(0, 1); plt.ylim(0, 1)
plt.xlabel("Recall"); plt.ylabel("Precision")
plt.title(f"Precision–Recall (PRC-AUC = {my_pr_auc:.3f})")
plt.grid(True, alpha=0.3)
plt.legend(loc="lower left")
plt.tight_layout()
plt.show()
