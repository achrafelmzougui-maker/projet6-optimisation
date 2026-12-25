# %% Projet 6 — Validation statistique d’une méthode de diagnostic médical
# Achraf Elmzougui • Master ISI • Statistiques et optimisation
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

sortie = Path("resultats")
sortie.mkdir(exist_ok=True)
graine = 42
alpha = 0.05

# %% Observations et échantillonnage
base = load_breast_cancer(as_frame=True)
X = base.data
assert list(base.target_names) == ["malignant", "benign"]
y = (base.target == 0).astype(int)  # 1 pour malin et 0 pour bénin
assert not X.isna().any().any() and not X.duplicated().any()
appr, test = train_test_split(X.index.to_numpy(), test_size=0.30,
                              random_state=graine, stratify=y)
assert not np.intersect1d(appr,test).size and len(appr)+len(test) == len(y)
print("Nombre de mesures par cas", X.shape[1])
print("Échantillon          Bénins   Malins    Total")
for nom, idx in [("Apprentissage",appr),("Test",test),("Total",X.index)]:
    nb = int(y.loc[idx].sum())
    print(f"{nom:18s} {len(idx)-nb:8} {nb:8} {len(idx):8}")

# %% Méthode A — Régression logistique par descente de gradient
# Les paramètres de la standardisation sont calculés sur l’apprentissage seul.
mu = X.loc[appr].mean()
sigma = X.loc[appr].std(ddof=0)
assert (sigma > 0).all()
U = ((X.loc[appr]-mu)/sigma).to_numpy()
V = ((X.loc[test]-mu)/sigma).to_numpy()
cible = y.loc[appr].to_numpy()
def sigmoide(z):
    return 1 / (1 + np.exp(-z))

w = np.zeros(U.shape[1])
b = 0.0
eta = 0.1
iterations = 1000
couts = []
for k in range(iterations+1):
    z = U @ w + b
    proba = sigmoide(z)
    # Coût logistique moyen, calcul stable de log(1 + exp(z)) – y*z.
    couts.append(np.mean(np.logaddexp(0,z)-cible*z))
    if k == iterations:
        break
    erreur = proba - cible
    gradient_w = U.T @ erreur / len(U)
    gradient_b = erreur.mean()
    w = w - eta * gradient_w
    b = b - eta * gradient_b
A = (sigmoide(V @ w + b) >= 0.5).astype(int)
print(f"Coût initial = {couts[0]:.6f}   Coût final = {couts[-1]:.6f}")
pd.DataFrame({"iteration":range(iterations+1),"cout":couts}).to_csv(
    sortie/"cout.csv",index=False)

# %% Méthode B — Arbre de décision et gain d’information
# Coupures binaires sur des mesures continues. Critère d’entropie du cours.
arbre = DecisionTreeClassifier(criterion="entropy",max_depth=4,random_state=graine)
arbre.fit(X.loc[appr],cible)
B = arbre.predict(X.loc[test])
racine = arbre.tree_
gauche, droite = racine.children_left[0], racine.children_right[0]
gain = racine.impurity[0] - sum(racine.n_node_samples[j]*racine.impurity[j]
                              for j in (gauche,droite))/len(appr)
print(f"Première coupure : {X.columns[racine.feature[0]]} <= {racine.threshold[0]:.5f}")
print(f"Entropie initiale = {racine.impurity[0]:.5f}   Gain = {gain:.5f}")
print("Profondeur",arbre.get_depth(),"• Nombre de feuilles",arbre.get_n_leaves())

# %% Performances observées
verite = y.loc[test].to_numpy()
def bilan(p):
    benins = verite == 0
    malins = verite == 1
    return [sum(p==verite),sum(p!=verite),100*np.mean(p==verite),
            sum(p[malins]==0),sum(p[benins]==1)]
scores = pd.DataFrame([bilan(A),bilan(B)],index=["A","B"],
    columns=["Corrects","Erreurs","Exactitude (%)","Malins manqués","Fausses alertes"])
print(scores.round(2).to_string())
scores.to_csv(sortie/"performances.csv",index_label="Methode")

# %% Différences individuelles
# Une ligne par cas, deux réponses sur le même cas.
XA = (A == verite).astype(int)
XB = (B == verite).astype(int)
D = XA - XB
n = len(D)
d = D.mean()
s = D.std(ddof=1)
assert np.isclose(d, XA.mean()-XB.mean()) and s > 0
resultats = pd.DataFrame(dict(ligne=test,reference=verite,A=A,B=B,XA=XA,XB=XB,D=D))
resultats.to_csv(sortie/"predictions.csv",index=False)
print(resultats.groupby(["XA","XB"]).size().rename("Effectif").to_string())
print(f"n = {n}   Somme D = {D.sum()}   Somme D² = {(D**2).sum()}")
print(f"Moyenne = {d:.6f}   Écart-type corrigé = {s:.6f}")

# %% Intervalle de confiance de la moyenne et test bilatéral
# TD corrigé, exercices 9 et 10. L’approximation normale est utilisée pour D.
se = s / np.sqrt(n)
seuil = norm.ppf(1-alpha/2)
marge = seuil * se
bas, haut = d-marge, d+marge
Z = (d-0)/se
p = 2*norm.sf(abs(Z))
rejet = abs(Z)>seuil
assert rejet == (p<alpha) == (bas>0 or haut<0)
texte = (f"Erreur type = {se:.6f}   Marge = {marge:.6f}\n"
         f"Écart A − B = {d*100:.2f} points\n"
         f"IC approximatif à 95 % = [{100*bas:.2f} , {100*haut:.2f}] points\n"
         f"Z = {Z:.4f}   Seuil = {seuil:.4f}   p = {p:.6f}\n"
         + ("Rejet de H0 au seuil de 5 %." if rejet else "H0 non rejetée au seuil de 5 %."))
print(texte)
(sortie/"bilan.txt").write_text(texte+"\n",encoding="utf-8")

# %% Vérification par la loi binomiale du cours
# Si H0 est vraie, pour un désaccord, chaque méthode a une chance sur deux
# d’être la seule correcte. On considère les deux extrémités de la loi.
from math import comb
m = int((D != 0).sum())
k = int((D == 1).sum())
limite = min(k, m-k)
probabilite = min(1.0, 2*sum(comb(m,j)*0.5**m for j in range(limite+1)))
print(f"Sur {m} désaccords, A seule a raison {k} fois.")
print(f"Probabilité bilatérale sous H0 = {probabilite:.6f}")
with (sortie/"bilan.txt").open("a", encoding="utf-8") as f:
    f.write(f"Probabilité bilatérale binomiale = {probabilite:.6f}\n")

# %% Visualisation
fig, axes = plt.subplots(1,2,figsize=(10,3.7),layout="constrained")
a,c = axes
a.plot(couts,color="#006F68",lw=2)
a.set(xlabel="Itération",ylabel="Coût moyen",title="Apprentissage de la méthode A")
a.set_ylim(bottom=0)
couleurs = ["#006F68","#AD491E"]
for j,code in enumerate(["A","B"]):
    valeurs = scores.loc[code,["Malins manqués","Fausses alertes"]].to_numpy()
    barres = c.bar(np.arange(2)+(j-0.5)*0.34,valeurs,width=0.34,
                   label=["A · Logistique","B · Arbre"][j],color=couleurs[j])
    c.bar_label(barres,padding=3,fmt="%.0f")
c.set_xticks([0,1],["Malins manqués","Fausses alertes"])
c.set(ylabel="Nombre de cas",title="Erreurs sur les mêmes cas de test")
c.set_ylim(0,scores[["Malins manqués","Fausses alertes"]].max().max()*1.5+1)
c.legend(frameon=False,ncol=2,loc="upper center",fontsize=9)
for ax in axes:
    ax.spines[["right","top"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=0.22)
fig.savefig(sortie/"comparaison.png",dpi=175,bbox_inches="tight")
plt.show()
