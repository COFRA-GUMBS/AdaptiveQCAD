import os
import pandas as pd
import sys

AbsRootDir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../'))
sys.path.append(AbsRootDir)
GenerateFilePath = os.path.join(AbsRootDir, 'Data', 'generate')

directories = [
    (f'{GenerateFilePath}/clusters/', 'clusters_v1.2'),
    (f'{GenerateFilePath}/clusters/withoutgower/', 'clusters_withoutgower_v1.2'),
    (f'{GenerateFilePath}/clusters/withoutgower/v1.2.1/', 'clusters_withoutgower_v1.2.1'),
    (f'{GenerateFilePath}/qcad_radius/v1.1/', 'qcad_radius_v1.1'),
    (f'{GenerateFilePath}/qcad_radius/v1.2/', 'qcad_radius_v1.2'),
    (f'{GenerateFilePath}/qcad_radius/v1.2.1/', 'qcad_radius_v1.2.1')
]

all_metrics = ['ROC AUC', 'PRC AUC', 'Precision@N', 'Recall@N', 'F1@N']

records = []

for directory, label in directories:
   for file in os.listdir(directory):
        if file.endswith('metrics.csv'):
            file_path = os.path.join(directory, file)
            parts = file.split('_')
            dataset_name = parts[0]
            dynamic_label = label
            if label.startswith('clusters'):
                dynamic_label = parts[1]
            df = pd.read_csv(file_path)
            record = {
                'Dataset': dataset_name,
                'Version': f"{label}_{dynamic_label}"
            }
            for metric in all_metrics:
                metric_row = df[df['Metric'] == metric]
                if not metric_row.empty:
                    record[metric] = metric_row['Score'].values[0]
                else:
                    record[metric] = None 
            records.append(record)

metrics_df = pd.DataFrame(records)

output_csv_path = os.path.join(GenerateFilePath, "aggregated_metrics_by_dataset.csv")
metrics_df.to_csv(output_csv_path, index=False)

print(f"Fichier CSV généré avec succès : {output_csv_path}")
