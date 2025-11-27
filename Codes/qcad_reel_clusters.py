import os
import sys
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'QCADs/')))
AbsRootDir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../'))
sys.path.append(AbsRootDir)

from QCAD_cluster import QCAD_cluster as QCAD  # type: ignore
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../Utilities/original')))
from ContextualAnomalyInject import GenerateData  # type: ignore
from big_dataset_dict import datasets

#methods = ['kmean', 'dbscan', 'birch', 'agglomerative', 'affinity']
methods = ['kmean']
GenerateFilePath = os.path.join(AbsRootDir, 'Data/generate')
DataDir = os.path.join(AbsRootDir, 'Data/original/raw')


results = []

for dataset_name, config in datasets.items():
    for method in methods:
        try:
            print(f"\n Dataset: {dataset_name} | Méthode: {method}")
            if dataset_name not in ["hepatitis"]: #"EnergyEfficiency","gasEmission"
                continue
            clustered_file = os.path.join(DataDir, f"{dataset_name}_{method}.csv")
            if not os.path.exists(clustered_file):
                print(f"   Cluster file missing: {clustered_file}")
                continue

            clustered_df = pd.read_csv(clustered_file)

            injected_file = os.path.join(GenerateFilePath, f"{dataset_name}Gen1.csv")
            if not os.path.exists(injected_file):
                print(f"   Injected file missing, processing injection: {injected_file}")
                RawDataSetPath = os.path.join(DataDir, f"{dataset_name}.csv")
                syn_injected = GenerateData(
                    RawDataSetPath,
                    config["MyColList"],
                    config["MyContextList"],
                    config["MyBehaveList"],
                    config["MyBehaveList"],  # NumCols = MyBehaveList
                    config["anomaly_value"],
                    42
                )
                syn_injected.to_csv(injected_file, sep=',', index=False)

            syn_df = pd.read_csv(injected_file, sep=',').dropna()

            syn_df['cluster_label'] = clustered_df['cluster_label']

            AllColsWithTruth = config["MyColList"] + ['ground_truth', 'cluster_label']
            MyColList = config["MyColList"]
            MyContextList = config["MyContextList"]
            MyBehaveList = config["MyBehaveList"]

            MyDataSet = syn_df[AllColsWithTruth]

            my_pr_auc, my_roc_score, P_at_n_value, duration1, duration3, MyDataSet, _ = QCAD(
                MyDataSet,
                AllColsWithTruth,
                MyContextList,
                MyBehaveList,
                config["neighbour_value"],
                config["anomaly_value"],
                f'{GenerateFilePath}/',
                f'{dataset_name}_{method}'

            )
            output_csv = os.path.join(AbsRootDir, f'Results/{method}_score_on_{dataset_name}.csv')
            MyDataSet.to_csv(output_csv, index=False)

            print(f" Resuly: PR AUC={my_pr_auc:.4f}, ROC AUC={my_roc_score:.4f}, P@N={P_at_n_value:.4f}, Duration={duration3:.2f}s")

            results.append({
                "Dataset": dataset_name,
                "Method": method,
                "PR_AUC": my_pr_auc,
                "ROC_AUC": my_roc_score,
                "P@N": P_at_n_value,
                "Duration(s)": duration3
            })

        except Exception as e:
            print(f" Error on {dataset_name} / {method} : {e}")
            continue

# === Résumé final
results_df = pd.DataFrame(results)
summary_path = os.path.join(AbsRootDir, f'Results/kmean_cluster_{results["Dataset"]}_results.csv')
results_df.to_csv(summary_path, index=False)

print("\n QCAD step succed.")
print(f" Saved at : {summary_path}")
