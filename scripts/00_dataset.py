# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "datasets",
#     "huggingface_hub",
#     "pandas",
# ]
# ///

# S07 · Tri automatique de tickets support IT · Contrôle et publication du dataset sur le Hub
# Lancer en LOCAL (lit les fichiers du repo) : tâche VS Code "Local : lancer un script"
#   ou  .\local.ps1 -Script scripts\00_dataset.py

import os
import pandas as pd
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 30); pd.set_option("display.max_colwidth", 80)

# 00 · Publication du dataset de tickets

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
creer_repo(DATASET_ID, "dataset")
creer_repo(MODEL_ID)

import pandas as pd
LABELS = ['reseau', 'acces', 'materiel', 'logiciel']
df = pd.read_csv("data/tickets.csv").dropna(subset=["text", "label"])
df["text"] = df["text"].str.strip()
print("Doublons supprimés :", df.duplicated("text").sum())
df = df.drop_duplicates("text")
inconnus = set(df["label"]) - set(LABELS)
assert not inconnus, f"Labels inconnus : {inconnus}"
print(len(df), "tickets")
print(pd.crosstab(df["auteur"], df["label"], margins=True))

df["nb_mots"] = df["text"].str.split().str.len()
print(df.groupby("label")["nb_mots"].describe())

from datasets import Dataset, ClassLabel, DatasetDict
full = Dataset.from_pandas(df[["text", "label", "auteur"]], preserve_index=False)
full = full.cast_column("label", ClassLabel(names=LABELS))
tmp = full.train_test_split(test_size=0.3, stratify_by_column="label", seed=42)
vt = tmp["test"].train_test_split(test_size=0.5, stratify_by_column="label", seed=42)
ds = DatasetDict({"train": tmp["train"], "validation": vt["train"], "test": vt["test"]})
print(ds)

ds.push_to_hub(DATASET_ID)
print("https://huggingface.co/datasets/" + DATASET_ID)

from huggingface_hub import DatasetCard
card = DatasetCard(f"""---
language: [fr]
license: cc-by-4.0
task_categories: [text-classification]
---
# {DATASET_ID}

Dataset créé par le groupe {GROUPE} du Datalab Comp. (YLabs Ynov), projet S07 Tri automatique de tickets support IT.

## Contenu
Tickets de support IT fictifs rédigés par le groupe. Colonnes `text`, `label` (reseau, acces, materiel, logiciel), `auteur`.

## Constitution
(qui a écrit / collecté les données, comment, en combien de temps)

## Limites et biais
(style limité, nombre d'auteurs, couverture des cas, anonymisation)
""")
card.push_to_hub(DATASET_ID)
print("Dataset card publiée : https://huggingface.co/datasets/" + DATASET_ID)
