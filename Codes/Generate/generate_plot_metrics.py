import os
import pandas as pd
import matplotlib.pyplot as plt
import sys
import datetime
import numpy as np
import re

AbsRootDir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../'))
sys.path.append(AbsRootDir)
GenerateFilePath = os.path.join(AbsRootDir, 'Data', 'generate','synth64')

directories = [
    (f'{GenerateFilePath}/clusters/', 'clusters'),
    (f'{GenerateFilePath}/qcad/', 'qcad'),
    #(f'{GenerateFilePath}/qcad_radius/synthetique_v1_64/', 'qcad_radius'),
]

all_metrics = ['ROC AUC', 'PRC AUC', 'Precision@N', 'Recall@N', 'F1@N']

for metric_name in all_metrics:
    combined_data = {}

    for directory, label in directories:
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.endswith('metrics.csv'):
                    file_path = os.path.join(root, file)
                    parts = file.split('_')
                    dataset_name = parts[0]
                    dynamic_label = label
                    if label == 'clusters':
                        dynamic_label = parts[1]
                    df = pd.read_csv(file_path)
                    metric_row = df[df['Metric'] == metric_name]
                    if not metric_row.empty:
                        score = metric_row['Score'].values[0]
                        if dataset_name not in combined_data:
                            combined_data[dataset_name] = {}
                        combined_data[dataset_name][dynamic_label] = score

    if not combined_data:
        continue

    plt.figure(figsize=(10, 6))
    datasets = sorted(combined_data.keys(), key=lambda s: [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]) # sort the end of the dataset number (for synthetical)

    all_labels = set()
    for dataset_scores in combined_data.values():
        all_labels.update(dataset_scores.keys())

    for label in sorted(all_labels):
        y_scores = [combined_data[d].get(label, np.nan) for d in datasets]
        plt.plot(datasets, y_scores, marker='o', label=label)

    plt.xlabel('Dataset')
    plt.ylabel(metric_name)
    plt.title(f'{metric_name} comparé entre répertoires')
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()

    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M")  
    filename = f"Data/generate/synth64/plot/plot_{metric_name.replace(' ', '_')}_{timestamp}.png"
    plt.savefig(filename)
    plt.show()
