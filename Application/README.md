# Projet 6 • Comparaison de deux modèles

Après extraction du ZIP, ouvrez `Application/index.html` dans Chrome ou Firefox. Le fichier fonctionne hors ligne sans installation. Le notebook placé à la racine du dossier permet aussi de reproduire le calcul dans Google Colab. Pour une démonstration, commencez par le cas n° 5. Consultez ensuite les dix désaccords et l’onglet « Résultats du test ». Avec « Modifier les mesures », remplacez une ou plusieurs valeurs avant de lancer le calcul. Les simulations restent dans le navigateur et ne sont pas incluses dans le CSV du test.

## Reproduire le calcul

Sous Windows, ouvrez PowerShell dans le dossier `Application` de l’archive extraite. Avec Python 3.12 installé, exécutez les commandes suivantes.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe generer.py
```

Le générateur exécute analyse.py et remplit le modèle interface.html.in pour créer index.html. Les 30 poids, le biais, les paramètres de standardisation et les nœuds de l’arbre proviennent du calcul Python. Le navigateur applique les deux modèles à chaque vecteur de mesures. Les tests statistiques restent ceux de l’échantillon initial. Les résultats présentés correspondent au découpage obtenu avec la graine 42.

Pour vérifier les prédictions avec Node.js (version 18 ou ultérieure), exécutez `node verifier.cjs` après la génération. Le contrôle compare les deux classes et les scores de 171 lignes à resultats/predictions.csv avec un DOM simulé.

## Données et portée

Wolberg, W., Mangasarian, O., Street, N. et Street, W. (1993), [Breast Cancer Wisconsin (Diagnostic)](https://doi.org/10.24432/C5DW2B), UCI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Les données sont fournies par scikit-learn. La cible est recodée, l’échantillon est divisé et les 171 cas de test sont intégrés avec leurs indices. Ne saisissez que des mesures fictives ou celles de la base publique. Usage pédagogique uniquement, sans validation clinique.
