import os
import pandas as pd
from sklearn.cluster import DBSCAN, Birch, AgglomerativeClustering, AffinityPropagation
from time import time
from kneed import KneeLocator
from sklearn.cluster import KMeans
# Suppression du warning lié aux CPU
os.environ["LOKY_MAX_CPU_COUNT"] = "16"

AbsRootDir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../'))
DataDir = os.path.join(AbsRootDir, 'Data/original/raw')
# Full dataset dictionary 
from big_dataset_dict import datasets
#methods = ['dbscan', 'birch', 'agglomerative', 'affinity']
methods = ['kmean']


def apply_clustering(method, df, X_context):
    if method == 'kmean':
        
        inertias = []
        d = {}
        range_k = range(2, 15)
        for k in range_k:
            kmeans = KMeans(n_clusters=k, n_init='auto', random_state=42)
            kmeans.fit(X_context)
    
            labels = kmeans.predict(X_context)
            d[k] = labels
            inertias.append(kmeans.inertia_)


        kneedle = KneeLocator(range_k, inertias, curve='convex', direction='decreasing')
        optimal_k = kneedle.knee
        labels = d[optimal_k]
    #if method == 'dbscan':
       # model = DBSCAN(eps=0.85, min_samples=5)
       # labels = model.fit_predict(X_context)

   # elif method == 'birch':
       # model = Birch(threshold=2.6, n_clusters=None)
        #labels = model.fit_predict(X_context)

    #elif method == 'agglomerative':
       # model = AgglomerativeClustering(
        #    n_clusters=None,
        #    distance_threshold=0.19,
         #   metric='precomputed',
         #   linkage='average'
        #)
        #labels = model.fit_predict(X_context)

    #elif method == 'affinity':
        #model = AffinityPropagation(random_state=42)
        #labels = model.fit_predict(X_pca)

    #else:
       # raise ValueError(f"Clustering method '{method}' non supportée.")

    return labels

t0 = time() 
for dataset_name, config in datasets.items():
     
   
    input_path = os.path.join(DataDir, f"{dataset_name}.csv")
    if dataset_name in ["hepatitis"]: #"EnergyEfficiency","gasEmission"
        if not os.path.exists(input_path):
            print(f"Dataset missing : {input_path}")
            continue

        print(f"\ Process dataset : {dataset_name}")

        df = pd.read_csv(input_path)
        context_cols = config["MyContextList"]

        X_context = df[context_cols]

        for method in methods:
            print(f" Méthod: {method}")

            df_copy = df.copy()
            try:
                labels = apply_clustering(method, df_copy, X_context)
            except Exception as e:
                print(f"Error with {method} : {e}")
                continue

            df_copy['cluster_label'] = labels
            output_name = f"{dataset_name}_{method}.csv"
            output_path = os.path.join(DataDir, output_name)

            if os.path.exists(output_path):
                print(f"already existing, skipping : {output_name}")
                continue
            
            df_copy.to_csv(output_path, index=False)

            n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
            print(f"   Detected clusters : {n_clusters} | saved : {output_name}")
    t1 = time()  # to record time 
    duration1 = round(t1 - t0, ndigits=4)

print(f"\n Clustering succed - time : {duration1}")
