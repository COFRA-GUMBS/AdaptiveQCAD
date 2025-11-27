@echo off
echo === Étape 1 : Création de l'environnement virtuel qcad-env avec Python 3.9 ===
py -3.9 -m venv qcad-env

echo === Étape 2 : Activation de l'environnement ===
call qcad-env\Scripts\activate

echo === Étape 3 : Mise à jour de pip ===
python -m pip install --upgrade pip

echo === Étape 4 : Installation des packages fondamentaux (numpy, scipy, cython) ===
pip install numpy==1.23.5 scipy==1.9.3 cython==0.29.36

echo === Étape 5 : Installation de wheel pour éviter les erreurs de build ===
pip install wheel

echo === Étape 6 : Installation des dépendances principales ===
pip install scikit-learn==0.24.2 pandas matplotlib plotly gower six joblib

echo === Étape 7 : Installation de scikit-garden depuis GitHub (version corrigée) ===
pip install git+https://github.com/scikit-garden/scikit-garden.git

echo.
echo L'environnement qcad-env est prêt à être utilisé.
pause
