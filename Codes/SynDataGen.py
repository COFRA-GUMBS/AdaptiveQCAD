import numpy as np
import sys
import random
import math
import pandas as pd
import os
random.seed(42)
np.random.seed(42)
AbsRootDir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../'))
sys.path.append(os.path.join(AbsRootDir, 'Utilities/original'))
from ContextualAnomalyInject import GenerateData 

random.seed(42)
np.random.seed(42)

def GenSynDataset_GlobalGMM(num_con, num_con_cat, num_behave, sample_size, num_gaussian, my_scheme="S1"):
    syn_data_set = pd.DataFrame()
    num_con_numeric = num_con - num_con_cat

    # 1. Affecter un cluster global à chaque ligne
    cluster_assignments = np.random.choice(num_gaussian, size=sample_size)
    syn_data_set["cluster"] = cluster_assignments  # ajout de la colonne cluster

    # 2. Générer les centroïdes pour chaque attribut numérique
    centroids_numeric = {
        f"con_num{i}": np.random.uniform(0, 1, size=num_gaussian)
        for i in range(num_con_numeric)
    }

    # 3. Calculer les variances
    variances_numeric = {}
    for i in range(num_con_numeric):
        means = centroids_numeric[f"con_num{i}"]
        var_dist = sum(abs(means[j] - means[k]) for j in range(num_gaussian) for k in range(j + 1, num_gaussian))
        variances_numeric[f"con_num{i}"] = var_dist / 64

    # 4. Générer les valeurs numériques
    for i in range(num_con_numeric):
        col = f"con_num{i}"
        values = [
            np.random.normal(loc=centroids_numeric[col][cid], scale=variances_numeric[col])
            for cid in cluster_assignments
        ]
        syn_data_set[col] = values

    # 5. Attributs catégoriels
    centroids_cat = {
        f"con_num_cat{r}": np.random.randint(0, 11, size=num_gaussian)
        for r in range(num_con_cat)
    }

    variances_cat = {}
    for r in range(num_con_cat):
        col = f"con_num_cat{r}"
        means = centroids_cat[col]
        var_dist = sum(abs(means[j] - means[k]) for j in range(num_gaussian) for k in range(j + 1, num_gaussian))
        variances_cat[col] = max(1, int(var_dist / 4))

    for r in range(num_con_cat):
        col = f"con_num_cat{r}"
        values = []
        for cid in cluster_assignments:
            mean = centroids_cat[col][cid]
            var = variances_cat[col]
            low = max(0, mean - var)
            high = min(20, mean + var + 1)
            values.append(np.random.randint(low, high))
        syn_data_set[col] = values

    # 6. Attributs comportementaux
    for l in range(num_behave):
        behave_col = f"behave_num{l}"
        attr_value_behave = np.zeros(sample_size)

        for ind_num in range(num_con_numeric):
            coeff = random.uniform(0, 1)
            if random.uniform(0, 1) > 2/3:
                coeff = 0
            col = f"con_num{ind_num}"
            if my_scheme == "S1":
                attr_value_behave += coeff * syn_data_set[col]
            elif my_scheme == "S2":
                attr_value_behave += coeff * np.power(syn_data_set[col], 3)
            elif my_scheme == "S3":
                attr_value_behave += coeff * np.sin(syn_data_set[col])
            elif my_scheme == "S4":
                attr_value_behave += coeff * np.log(1 + abs(syn_data_set[col]))
            else:
                coeffs = [random.uniform(0, 1) if random.random() <= 2/3 else 0 for _ in range(4)]
                attr_value_behave += (
                    coeffs[0] * syn_data_set[col] +
                    coeffs[1] * np.power(syn_data_set[col], 3) +
                    coeffs[2] * np.sin(math.pi * syn_data_set[col]) +
                    coeffs[3] * np.log(1 + abs(syn_data_set[col]))
                )

        for ind_cat in range(num_con_cat):
            coeff = random.uniform(0, 1)
            if random.uniform(0, 1) > 2/3:
                coeff = 0
            col = f"con_num_cat{ind_cat}"
            if my_scheme == "S1":
                attr_value_behave += coeff * syn_data_set[col]
            elif my_scheme == "S2":
                attr_value_behave += coeff * np.power(syn_data_set[col], 3)
            elif my_scheme == "S3":
                attr_value_behave += coeff * np.sin(syn_data_set[col])
            elif my_scheme == "S4":
                attr_value_behave += coeff * np.log(1 + abs(syn_data_set[col]))
            else:
                coeffs = [random.uniform(0, 1) if random.random() <= 2/3 else 0 for _ in range(4)]
                attr_value_behave += (
                    coeffs[0] * syn_data_set[col] +
                    coeffs[1] * np.power(syn_data_set[col], 3) +
                    coeffs[2] * np.sin(syn_data_set[col]) +
                    coeffs[3] * np.log(1 + abs(syn_data_set[col]))
                )

        noise = np.random.uniform(0, 0.05, sample_size)
        syn_data_set[behave_col] = attr_value_behave + noise

    return syn_data_set

#df1 = GenSynDataset_GlobalGMM(
#    num_con=5,
#    num_con_cat=2,
#    num_behave=5,
#    sample_size=500,
#    num_gaussian=5,
#    my_scheme="S3"
#)
#df1.to_csv(path, index=False)b
df2 = GenSynDataset_GlobalGMM(
    num_con=20,
    num_con_cat=6,
    num_behave=5,
    sample_size=500,
    num_gaussian=5,
    my_scheme="S2"
)

df2.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize7_500.csv", index=False)
context_cols = [f'con_num{i}' for i in range(14)] + [f'con_num_cat{j}' for j in range(6)]
MyRandomState = 42



#MyContextList = ['con_num0', 'con_num1', 'con_num2', 'con_num_cat0', 'con_num_cat1']
MyBehaveList = [
    'behave_num0', 'behave_num1', 'behave_num2', 'behave_num3',
    'behave_num4'
] 
MyColList = MyBehaveList + context_cols
AllColsWithTruth = ['ground_truth'] + MyColList

path = f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize7_500.csv"
injected_path = f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize7Gen1_500.csv"

syn_injected = GenerateData(path, MyColList, context_cols, MyBehaveList, MyBehaveList, 12, MyRandomState)
syn_injected.to_csv(injected_path, sep=',', index=False)
#df2 = GenSynDataset_GlobalGMM(
#    num_con=5,
#    num_con_cat=2,
#    num_behave=5,
#    sample_size=2000,
#    num_gaussian=5,
#    my_scheme="S2"
#)
#
#df2.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize2.csv", index=False)
#df3 = GenSynDataset_GlobalGMM(
#    num_con=5,
#    num_con_cat=2,
#    num_behave=5,
#    sample_size=2000,
#    num_gaussian=5,
#    my_scheme="S3"
#)
#
#df3.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize3.csv", index=False)
#df4 = GenSynDataset_GlobalGMM(
#    num_con=5,
#    num_con_cat=2,
#    num_behave=5,
#    sample_size=2000,
#    num_gaussian=5,
#    my_scheme="S4"
#)
#
#df4.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize4.csv", index=False)
#df5 = GenSynDataset_GlobalGMM(
#    num_con=5,
#    num_con_cat=2,
#    num_behave=5,
#    sample_size=2000,
#    num_gaussian=5,
#    my_scheme="S5"
#)
#
#df5.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize5.csv", index=False)
#
#
#
#
#df1 = GenSynDataset_GlobalGMM(
#    num_con=20,
#    num_con_cat=6,
#    num_behave=5,
#    sample_size=2000,
#    num_gaussian=5,
#    my_scheme="S1"
#)
#
#df1.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize6.csv", index=False)
#df2 = GenSynDataset_GlobalGMM(
#    num_con=20,
#    num_con_cat=6,
#    num_behave=5,
#    sample_size=2000,
#    num_gaussian=5,
#    my_scheme="S2"
#)
#
#df2.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize7.csv", index=False)
#df3 = GenSynDataset_GlobalGMM(
#    num_con=20,
#    num_con_cat=6,
#    num_behave=5,
#    sample_size=2000,
#    num_gaussian=5,
#    my_scheme="S3"
#)
#
#df3.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize8.csv", index=False)
#df4 = GenSynDataset_GlobalGMM(
#    num_con=20,
#    num_con_cat=6,
#    num_behave=5,
#    sample_size=2000,
#    num_gaussian=5,
#    my_scheme="S4"
#)
#
#df4.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize9.csv", index=False)
#df5 = GenSynDataset_GlobalGMM(
#    num_con=20,
#    num_con_cat=6,
#    num_behave=5,
#    sample_size=2000,
#    num_gaussian=5,
#    my_scheme="S5"
#)
#
#df5.to_csv(f"{AbsRootDir}/Data/generate/synth64/SynDataSetClusterize10.csv", index=False)