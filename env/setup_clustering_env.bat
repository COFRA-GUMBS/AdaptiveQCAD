@echo off
echo === Étape 1 : Création de l'environnement virtuel clustering-env ===
py -3.9 -m venv clustering-env

echo === Étape 2 : Activation de l'environnement ===
call clustering-env\Scripts\activate

echo === Étape 3 : Mise à jour de pip ===
python -m pip install --upgrade pip

echo === Étape 4 : Installation des bibliothèques de clustering ===
pip install numpy pandas matplotlib scikit-learn gower plotly seaborn umap-learn kneed

echo.
echo L'environnement clustering-env est prêt à être utilisé.
pause
