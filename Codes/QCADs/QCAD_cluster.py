
import time
import numpy as np
import pandas as pd
from skgarden import RandomForestQuantileRegressor
from scipy import stats
from sklearn.metrics import precision_recall_curve, auc, roc_auc_score, roc_curve
from sklearn.metrics import roc_auc_score, precision_recall_curve, auc, roc_curve, confusion_matrix, classification_report
import os
def QCAD_cluster(data, MyColList, MyContextList, MyBehaveList, neighbour_value, anomaly_value, output_metric_dir, dataset_name,step_width=1):
    t0 = time.time()
    MyDataSet = data[MyColList].copy()
    cluster_ids = data['cluster_label'].unique()

    all_raw_score_df = pd.DataFrame(columns=MyBehaveList)
    quantile_vec_all_global = {}

    for cluster_id in cluster_ids:
        cluster_data = MyDataSet[data['cluster_label'] == cluster_id]
        if len(cluster_data) < 1:
            continue

        X_train = cluster_data[MyContextList]
        y_train_all = cluster_data[MyBehaveList]

        # Entraîner un QRF par feature comportementale
        #qrf_models = {}
        for idx in cluster_data.index:
            x_test = cluster_data.loc[[idx], MyContextList]
            y_test = cluster_data.loc[[idx], MyBehaveList]
            X_train_final = X_train.drop(index=idx)
            y_train_final = y_train_all.drop(index=idx)

            quantile_bahave = []
            quantile_vec_all = {}
            for behave_col in MyBehaveList:
                rfqr = RandomForestQuantileRegressor(random_state=0, min_samples_split=10, n_estimators=10)
                rfqr.set_params(max_features=X_train_final.shape[1] // 1)
                rfqr.fit(X_train_final, y_train_final[[behave_col]])
                y_test_col = y_test[[behave_col]]

                quantile_vec = []
                quantile_location = -1
                scale_factor = (1000 / step_width)

                for q in np.arange(0, 100 / step_width):
                    q_val = q * step_width
                    q_left = rfqr.predict(x_test, quantile=q_val)[0]
                    q_right = rfqr.predict(x_test, quantile=min(100, q_val + step_width))[0]
                    quantile_vec.append(q_left)
                    if q_left <= y_test_col.iloc[0, 0] <= q_right:
                        quantile_location = int(q)

                quantile_vec_diff = np.diff(quantile_vec)
                quantile_vec_diff_rank = [sorted(quantile_vec_diff).index(x) for x in quantile_vec_diff]

                quantile_0 = rfqr.predict(x_test, quantile=0.001)
                quantile_25 = rfqr.predict(x_test, quantile=25)
                quantile_75 = rfqr.predict(x_test, quantile=75)
                quantile_100 = rfqr.predict(x_test, quantile=100)

                if (quantile_location == -1) and (y_test_col.iloc[0, 0] < quantile_0):
                    result_temp = (1 + abs(y_test_col.iloc[0, 0] - quantile_0) / (quantile_75 - quantile_25)) * np.max(quantile_vec_diff)
                    quantile_diff = result_temp[0] * scale_factor
                elif (quantile_location == -1) and (y_test_col.iloc[0, 0] > quantile_100):
                    normal_int_len = max(1e-9, quantile_75 - quantile_25)
                    result_temp = (1 + abs(y_test_col.iloc[0, 0] - quantile_100) / normal_int_len) * np.max(quantile_vec_diff)
                    quantile_diff = result_temp[0] * scale_factor
                else:
                    quantile_diff = quantile_vec_diff[quantile_location - 1] * scale_factor

                quantile_bahave.append(quantile_diff)
                quantile_vec_all[behave_col] = quantile_vec

            all_raw_score_df.loc[idx] = quantile_bahave
            quantile_vec_all_global[idx] = quantile_vec_all

    final_score_df = all_raw_score_df.add_suffix('_score')
    upper_end = 100
    if len(MyBehaveList) > 1:
        final_score_df = final_score_df.clip(upper=upper_end)

    weight_sum_vec = []
    for col_name in final_score_df.columns:
        weight_to_add = 0
        right_end = max(final_score_df[col_name])
        for bin_index in np.linspace(0, right_end, 101):
            number_in_bin = final_score_df[col_name][(final_score_df[col_name] > bin_index) & (final_score_df[col_name] < bin_index + 1)].count()
            weight_to_add += number_in_bin * (bin_index + 1)
        weight_sum_vec.append(weight_to_add)

    if len(MyBehaveList) > 1:
        weight_sum_vec = [1 + (max(weight_sum_vec) - x) / max(weight_sum_vec) for x in weight_sum_vec]
        for col_index, col_name in enumerate(final_score_df.columns):
            final_score_df[col_name] *= weight_sum_vec[col_index]

    final_score_df["weight_score"] = final_score_df.mean(axis=1).fillna(0)
    all_raw_score_df = all_raw_score_df.add_suffix('_quantile')
    raw_anomaly_score = final_score_df["weight_score"]
    percentiles = [stats.percentileofscore(raw_anomaly_score, i) for i in raw_anomaly_score]
    MyDataSet["anomaly_score"] = np.nan
    MyDataSet["raw_anomaly_score"] = np.nan
    
    MyDataSet.loc[final_score_df.index, "anomaly_score"] = percentiles
    MyDataSet.loc[final_score_df.index, "raw_anomaly_score"] = raw_anomaly_score
    #MyDataSet["anomaly_score"] = percentiles
    #MyDataSet["raw_anomaly_score"] = raw_anomaly_score
    MyDataSet = pd.concat([MyDataSet, all_raw_score_df, final_score_df], axis=1)
    eval_df = MyDataSet.dropna(subset=["anomaly_score", "ground_truth"])
    
    if eval_df["ground_truth"].nunique() < 2:
        print("[WARN] Trop peu de classes pour calculer les métriques ROC/PR.")
        return None, None, None, 0, 0, MyDataSet, quantile_vec_all
    
    my_pr_auc,my_roc_score,P_at_n_value=evaluate_and_save_metrics(eval_df, anomaly_value, output_metric_dir, dataset_name)
    t3 = time.time()
    duration3 = round(t3 - t0, ndigits=4)

    return my_pr_auc, my_roc_score, P_at_n_value, 0, duration3, MyDataSet, quantile_vec_all_global


def evaluate_and_save_metrics(MyDataSet, sample_value, output_dir="Results", dataset_name="dataset"):
    """
    Évalue les performances sur MyDataSet et enregistre toutes les métriques et matrices de confusion dans des fichiers CSV.

    Args:
        MyDataSet (pd.DataFrame): Doit contenir 'ground_truth' et 'anomaly_score'.
        sample_value (int): Le nombre d'anomalies à évaluer pour Precision@n.
        output_dir (str): Dossier où sauvegarder les résultats.
        dataset_name (str): Nom du dataset pour différencier les fichiers.
    """

    # S'assurer que le dossier de sortie existe
    os.makedirs(output_dir, exist_ok=True)
    y = np.array(MyDataSet["ground_truth"])
    pred = np.array(MyDataSet["anomaly_score"])

    my_roc_score = roc_auc_score(y, pred)

    top = MyDataSet.sort_values(by=['anomaly_score'], ascending=[False]).head(sample_value)
    TP_value = (top["ground_truth"] == 1).sum()

    P_at_n_value = TP_value / sample_value
    Recall_at_n_value = TP_value / MyDataSet["ground_truth"].sum()
    if (P_at_n_value + Recall_at_n_value) > 0:
        F1_at_n_value = 2 * (P_at_n_value * Recall_at_n_value) / (P_at_n_value + Recall_at_n_value)
    else:
        F1_at_n_value = 0.0

    precision_curve, recall_curve, _ = precision_recall_curve(y, pred, pos_label=1)
    my_pr_auc = auc(recall_curve, precision_curve)

    pred_labels = pd.Series(0, index=MyDataSet.index) #  série binaire alignée à MyDataSet
    top_indices = MyDataSet.sort_values(by='anomaly_score', ascending=False).index[:sample_value]
    pred_labels.loc[top_indices] = 1
    conf_matrix = confusion_matrix(y,  pred_labels)
    report = classification_report(y,  pred_labels, output_dict=True)

    metrics_df = pd.DataFrame({
        "Metric": ["ROC AUC", "PRC AUC", "Precision@N", "Recall@N", "F1@N"],
        "Score": [my_roc_score, my_pr_auc, P_at_n_value, Recall_at_n_value, F1_at_n_value]
    })
    metrics_df.to_csv(os.path.join(output_dir, f"{dataset_name}_metrics.csv"), index=False)

    conf_matrix_df = pd.DataFrame(
        conf_matrix,
        index=["Actual_0", "Actual_1"],
        columns=["Predicted_0", "Predicted_1"]
    )
    conf_matrix_df.to_csv(os.path.join(output_dir, f"{dataset_name}_confusion_matrix.csv"))

    report_df = pd.DataFrame(report).transpose()
    report_df.to_csv(os.path.join(output_dir, f"{dataset_name}_classification_report.csv"))

    print(f"Évaluation terminée pour {dataset_name}. Résultats sauvegardés dans {output_dir}.")
    return my_pr_auc, my_roc_score, P_at_n_value
