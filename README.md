# Validation statistique d’une méthode de diagnostic médical

**Achraf Elmzougui** · Master ISI · Université Ibn Tofail · Statistiques et optimisation · Projet 6

**[Ouvrir la démo interactive](https://achrafelmzougui-maker.github.io/projet6-optimisation/)** · [Voir la vidéo de 48 secondes](https://achrafelmzougui-maker.github.io/projet6-optimisation/Demo_Projet6_Achraf_Elmzougui.mp4) · [Télécharger le projet complet](https://github.com/achrafelmzougui-maker/projet6-optimisation/archive/refs/heads/main.zip)

| Ressource | Contenu |
| --- | --- |
| [Rapport PDF](https://achrafelmzougui-maker.github.io/projet6-optimisation/Rapport_Projet6_Achraf_Elmzougui.pdf) | Protocole, tests statistiques et limites de l’étude |
| [Présentation PDF](https://achrafelmzougui-maker.github.io/projet6-optimisation/Presentation_Projet6_Achraf_Elmzougui.pdf) | 11 diapositives |
| [Notebook Python](Projet6_Achraf_Elmzougui.ipynb) | Calculs et résultats reproductibles |
| [Application](Application/) | Code source, installation et vérification |
| [Prédictions](Application/resultats/predictions.csv) | Résultats des deux modèles pour chacun des 171 cas de test |

## Essayer la démonstration

1. Ouvrir la démo sur le cas nº 5. La régression logistique et l’arbre de décision donnent des réponses différentes. Comparer ces réponses à la classe de référence.
2. Choisir **Résultats du test** pour examiner les erreurs et les tests statistiques.
3. Revenir à **Explorer un cas** et modifier une mesure. La simulation ne change pas les résultats du test initial.

La régression logistique classe correctement 167 cas sur 171, contre 159 pour l’arbre de décision. Les huit erreurs d’écart correspondent à des cas malins manqués. Ces résultats portent sur un seul jeu de test et ne valident aucun usage clinique.

## Utilisation hors ligne

Extraire l’archive et ouvrir `Application/index.html` dans un navigateur. Les deux PDF et la vidéo se trouvent à la racine. Pour reproduire les calculs en Python, suivre les [instructions d’installation](Application/README.md).

Données adaptées de Wolberg, Mangasarian, Street et Street (1993), [Breast Cancer Wisconsin (Diagnostic)](https://doi.org/10.24432/C5DW2B), UCI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). La cible a été recodée et les données réparties entre apprentissage et test.
