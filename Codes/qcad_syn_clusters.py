import os
import pandas as pd
import sys

AbsRootDir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../'))
DataDir = os.path.join(AbsRootDir, 'Data/generate/')
GenerateDir = os.path.join(AbsRootDir, 'Data/generate/')
DataDir_bis =  os.path.join(AbsRootDir, 'Data/generate/clusters/')




sys.path.append(os.path.join(os.path.dirname(__file__), 'QCADs/'))
sys.path.append(AbsRootDir)
from QCAD_cluster import QCAD_cluster as QCAD  # type: ignore
sys.path.append(os.path.join(AbsRootDir, 'Utilities/original'))
from ContextualAnomalyInject import GenerateData  # type: ignore

methods = ['dbscan', 'birch', 'agglomerative', 'affinity', 'kmean']
datasets = [f"SynDataSetClusterize{i}" for i in range(6, 11)]



MyContextList, lb = [f'con_num{i}' for i in range(14)] + [f'con_num_cat{j}' for j in range(6)], "6to10"
#MyContextList, lb = [f'con_num{i}' for i in range(3)] + [f'con_num_cat{j}' for j in range(2)], "1to5"
ResultsCSV = os.path.join(AbsRootDir, 'Results/cluster_result{lb}.csv')
os.makedirs(os.path.dirname(ResultsCSV), exist_ok=True)
MyColList = [
    'behave_num0', 'behave_num1', 'behave_num2', 'behave_num3',
    'behave_num4'
] + MyContextList

AllColsWithTruth = ['ground_truth', 'cluster_label'] + MyColList

MyBehaveList = ['behave_num0', 'behave_num1', 'behave_num2', 'behave_num3', 'behave_num4']

anomaly_value = 50
neighbour_value = 500
MyRandomState = 42

results = []

for dataset in datasets:
    for method in methods:
        print(f"\n QCAD, {dataset} ({method})")
        clustered_injected_path = os.path.join(DataDir_bis, f"{dataset}Gen1_{method}.csv")

        if not os.path.exists(clustered_injected_path):
            print(f"Clustered file not found: {clustered_injected_path}")
            continue

        try:
            clustered_df = pd.read_csv(clustered_injected_path)

            if 'cluster_label' not in clustered_df.columns:
                print(f"cluster_label missing in: {clustered_injected_path}")
                continue

            MyDataSet = clustered_df[AllColsWithTruth]

            
            my_pr_auc, my_roc_score, P_at_n_value, duration1, duration3, MyDataSet, _ = QCAD(
                MyDataSet,
                AllColsWithTruth,
                MyContextList,
                MyBehaveList,
                neighbour_value,
                anomaly_value,
                f'{GenerateDir}/',
                f'{dataset}_{method}'
            )
            output_csv = os.path.join(AbsRootDir, f'Results/{method}_score_on_6to10_synth{dataset}.csv')
            MyDataSet.to_csv(output_csv, index=False)
            results.append({
                'dataset': dataset,
                'method': method,
                'pr_auc': round(my_pr_auc, 4),
                'roc_auc': round(my_roc_score, 4),
                'p_at_n': round(P_at_n_value, 4),
                'duration': round(duration3, 4)
            })

        except Exception as e:
            print(f"Erreur sur {dataset} ({method}) : {e}")
            results.append({
                'dataset': dataset,
                'method': method,
                'pr_auc': 'ERROR',
                'roc_auc': 'ERROR',
                'p_at_n': 'ERROR',
                'duration': 'ERROR'
            })

results_df = pd.DataFrame(results)
results_df.to_csv(ResultsCSV, index=False)
print(f"\n Result saved: {ResultsCSV}")
