# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "accelerate",
#     "datasets",
#     "huggingface_hub",
#     "matplotlib",
#     "numpy",
#     "pandas",
#     "protobuf",
#     "scikit-learn",
#     "sentencepiece",
#     "torch",
#     "transformers",
# ]
# ///

# S07 · Tri automatique de tickets support IT · Évaluation, figures, analyse d'erreurs
# Lancer sur GPU Hugging Face : tâche VS Code "HF Job : lancer un script"
#   ou  .\job.ps1 -Script scripts\03_evaluation.py -Flavor t4-small

import os
import matplotlib
matplotlib.use("Agg")   # pas d'écran : les figures sont enregistrées en fichiers
import pandas as pd
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 30); pd.set_option("display.max_colwidth", 80)

# 03 · Évaluation
# Métriques sur le jeu de test, matrice de confusion et analyse d'erreurs.

# Config du groupe : lue dans projet.env (passée par job.ps1 / local.ps1)
HF_ORG = os.environ.get("HF_ORG", "ynov")   # défini dans projet.env
GROUPE = os.environ.get("GROUPE", "groupeA")       # défini dans projet.env
MODEL_ID = f"{HF_ORG}/datalab-s07-tri-tickets-it-{GROUPE}"
DATASET_ID = f"{HF_ORG}/datalab-s07-tri-tickets-it-dataset-{GROUPE}"
CHECKPOINT = "almanach/camembert-base"
MAXLEN = 128

# Création des repos dans le resource group Ynov du labo (sinon le Hub refuse l'écriture)
from huggingface_hub import create_repo
RESOURCE_GROUP_ID = os.environ.get("RESOURCE_GROUP_ID") or None
def creer_repo(repo_id, repo_type="model"):
    create_repo(repo_id, repo_type=repo_type, exist_ok=True, resource_group_id=RESOURCE_GROUP_ID)
creer_repo(MODEL_ID)

from datasets import load_dataset
ds = load_dataset(DATASET_ID)   # publié par 00_dataset : train / validation / test, colonnes text + label
LABELS = ['reseau', 'acces', 'materiel', 'logiciel']
print(ds)

from huggingface_hub import upload_file
def publier_figure(path):
    """Envoie une figure / un CSV dans le repo du modèle (dossier eval/) pour la récupérer et la mettre dans docs/figures/."""
    upload_file(path_or_fileobj=path, path_in_repo=f"eval/{path}", repo_id=MODEL_ID)
    print("→", f"https://huggingface.co/{MODEL_ID}/blob/main/eval/{path}")

import torch, numpy as np, pandas as pd, matplotlib.pyplot as plt
from transformers import pipeline
from sklearn.metrics import classification_report, ConfusionMatrixDisplay
clf = pipeline("text-classification", model=MODEL_ID, device=0 if torch.cuda.is_available() else -1,
               truncation=True, max_length=MAXLEN, top_k=None)
test = ds["test"]
out = clf(test["text"], batch_size=64)
l2i = {l: i for i, l in enumerate(LABELS)}
proba = np.array([[next(o["score"] for o in res if o["label"] == l) for l in LABELS] for res in out])
y_pred, y_true = proba.argmax(1), np.array(test["label"])
print(classification_report(y_true, y_pred, target_names=LABELS, digits=3))
ConfusionMatrixDisplay.from_predictions(y_true, y_pred, display_labels=LABELS, xticks_rotation=30)
plt.tight_layout(); plt.savefig("confusion_matrix.png", dpi=120); publier_figure("confusion_matrix.png")

# Erreurs et nouveaux tickets
# Tester des tickets écrits par quelqu'un d'extérieur au groupe : c'est là que le biais de style se voit.

err = pd.DataFrame({"texte": test["text"], "vrai": [LABELS[i] for i in y_true], "prédit": [LABELS[i] for i in y_pred]})
print(err[err.vrai != err.prédit])

NOUVEAUX = [
    "bjr l'imprimante du 3e marche plus, elle dit hors ligne",
    "J'ai besoin d'accéder au dossier partagé Compta, est-ce possible de m'ajouter ?",
]
print([(t, max(r, key=lambda o: o["score"])["label"]) for t, r in zip(NOUVEAUX, clf(NOUVEAUX))])
