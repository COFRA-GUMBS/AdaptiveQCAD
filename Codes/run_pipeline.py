import subprocess
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# environment
CLUSTERING_PYTHON = os.path.abspath("env/clustering-env/Scripts/python.exe")
QCAD_PYTHON = os.path.abspath("env/qcad-env/Scripts/python.exe")

#Clustering step
CLUSTERING_SYN_SCRIPT, QCAD_SYN_SCRIPT, clustering_name_syn = os.path.join(BASE_DIR, "clustering_all_methods_syn_export.py"), os.path.join(BASE_DIR, "qcad_syn_clusters.py"), "on synthteic dataset"
CLUSTERING_REEL_SCRIPT, QCAD_REEL_SCRIPT, clustering_name_reel = os.path.join(BASE_DIR, "clustering_all_methods_reel_export.py"), os.path.join(BASE_DIR, "qcad_reel_clusters.py"), "on reel dataset"


print(f"[INFO] Python clustering : {CLUSTERING_PYTHON}")
print(f"[INFO] Script clustering : {CLUSTERING_REEL_SCRIPT}")

print("Step 1 : Clustering with Gower in clustering-env")
subprocess.run([CLUSTERING_PYTHON, CLUSTERING_REEL_SCRIPT], check=True)

print(f"Step 2 : Launch of {clustering_name_reel} in qcad-env")
subprocess.run([QCAD_PYTHON, QCAD_REEL_SCRIPT], check=True)

print("✅ Pipeline succeed.")
