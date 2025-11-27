import os
from sklearn.cluster import DBSCAN, Birch, AgglomerativeClustering, AffinityPropagation
from time import time
import sys
AbsRootDir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../'))
from kneed import KneeLocator
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
sys.path.append(os.path.join(AbsRootDir, 'Utilities/original'))
from ContextualAnomalyInject import GenerateData  # type: ignore
# Suppression of the warning link to the CPU
os.environ["LOKY_MAX_CPU_COUNT"] = "16"

AbsRootDir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../'))
DataDir = os.path.join(AbsRootDir, 'Data/generate/')
DataDir_bis =  os.path.join(AbsRootDir, 'Data/generate/')
file_prefix = 'SynDataSetClusterize'
file_range = range(6, 11)  # Datasets 1 to 5
context_cols = [f'con_num{i}' for i in range(14)] + [f'con_num_cat{j}' for j in range(6)]
#context_cols = [f'con_num{i}' for i in range(3)] + [f'con_num_cat{j}' for j in range(2)]
methods = ['dbscan', 'birch', 'agglomerative', 'affinity', 'kmean']

anomaly_value = 50 # by default for syn dataset
MyRandomState = 42
MyColList = [
    'behave_num0', 'behave_num1', 'behave_num2', 'behave_num3',
    'behave_num4'
] + context_cols

AllColsWithTruth = ['ground_truth', 'cluster_label'] + MyColList
MyBehaveList = ['behave_num0', 'behave_num1', 'behave_num2', 'behave_num3', 'behave_num4']

def apply_clustering(method, df, X_context):
    #t0 = time()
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
    elif method == 'dbscan':
        model = DBSCAN(eps=0.85, min_samples=5)
        labels = model.fit_predict(X_context)

    elif method == 'birch':
        model = Birch(threshold=2.6, n_clusters=None)
        labels = model.fit_predict(X_context)
        
    elif method == 'agglomerative':
        
        model = AgglomerativeClustering(
            n_clusters=None,
            distance_threshold=0.19,
            #metric='precomputed',
            linkage='average'
        )
        labels = model.fit_predict(X_context)

    elif method == 'affinity':
        model = AffinityPropagation(random_state=42)
        labels = model.fit_predict(X_context)
        
    else:
        raise ValueError(f"Clustering method '{method}' not supported.")
   # t1 = time()
    #duration= round(t1 - t0, 4)
    return labels

for i in file_range:
    file_name = f"{file_prefix}{i}"
    input_path = os.path.join(DataDir, f"{file_name}.csv")
    injected_path = os.path.join(DataDir_bis, f"{file_name}Gen1.csv")
    syn_injected = GenerateData(input_path, MyColList, context_cols, MyBehaveList, MyBehaveList, anomaly_value, MyRandomState)
    syn_injected.to_csv(injected_path, sep=',', index=False)
    df = syn_injected.dropna()
    X_context = df[context_cols]
    missing_cols = [col for col in context_cols if col not in df.columns]
    if missing_cols:
        print(f" Missing column in {file_name} : {missing_cols} — skipping.")
        continue

    for method in methods:
        print(f"\n Dataset: {file_name} | Method: {method}")

        df_copy = df.copy()
        try:
            t0= time()
            labels = apply_clustering(method, df_copy, X_context)
            t1= time()
            duration = round(t1 - t0,4)
        except Exception as e:
            print(f" Error with the {method} : {e}")
            continue

        df_copy['cluster_label'] = labels
        df_copy['cluster_duration'] = duration
        output_name = f"{file_name}Gen1_{method}.csv"
        output_path = os.path.join(DataDir_bis, output_name)
        df_copy.to_csv(output_path, index=False)

        n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
        print(f" Detected clusters : {n_clusters} | duration : {duration} | saved : {output_name} ")

print("\n All cluseter done.")
