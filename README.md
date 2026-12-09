# S07 · Tri automatique de tickets support IT

Datalab Comp. · YLabs Ynov · Projet Hugging Face n°07

Classer un ticket (réseau, accès, matériel, logiciel) pour aider un service IT à le router vers la bonne équipe.

| Tâche ML | Durée | Difficulté | Modèle de base | Métrique |
|---|---|---|---|---|
| Classification | 8 h (2 demi-journées) | Moyen | `almanach/camembert-base` | F1 macro |

## Liens du projet (à compléter)
| | Lien |
|---|---|
| Modèle | https://huggingface.co/datalab-comp-ynov/s07-tri-tickets-it-groupeA |
| Dataset | https://huggingface.co/datasets/datalab-comp-ynov/s07-tri-tickets-it-dataset-groupeA |

La démo Space est optionnelle pour ce sujet.

## Démarrer
1. Sur GitHub : **Use this template** > owner `Ynov-DataLab-Comp` > nom `s07-tri-tickets-it-<groupe>`
2. Cloner le repo, puis dans le dossier : `powershell -ExecutionPolicy Bypass -File .\setup.ps1`
3. `code .` > ouvrir un notebook > **Select Kernel** > **Colab** > **New Colab Server** > **GPU T4**
4. Remplir la cellule de config (`HF_ORG`, `GROUPE`) en haut de chaque notebook
5. Dupliquer le "Modèle de projet" dans Notion et y coller le lien de ce repo

## Organisation
```
notebooks/    00_dataset · 01_exploration · 02_training · 03_evaluation
data/         tickets.csv (à rédiger par le groupe) + guide de rédaction
app/          Space Gradio (app.py, requirements.txt, README du Space)
docs/         cahier des charges, analyse, REX, mémoire, figures/
```

## Avancement
### Demi-journée 1
- [ ] Cahier des charges validé
- [ ] ~300 tickets rédigés dans data/tickets.csv (répartis par membre)
- [ ] Dataset publié + dataset card (00)

### Demi-journée 2
- [ ] Fine-tuning (02)
- [ ] Évaluation F1 macro + matrice (03)
- [ ] Model card complétée
- [ ] REX + mémoire
- [ ] Optionnel : Space

## Règles Git du groupe
- 1 issue par tâche, 1 branche par tâche (`feat/...`), PR relue par un autre membre avant merge
- 1 notebook = 1 personne à la fois (un `.ipynb` modifié à deux = conflit JSON)
- Les sorties des notebooks sont nettoyées au commit (nbstripout, installé par `setup.ps1`)
- Poids des modèles et gros fichiers de données : sur le Hub, jamais sur Git
- Le runtime Colab ne voit pas les fichiers du PC : passer par le Hub ou par GitHub

## Livrables
1. Cahier des charges validé par le directeur de labo (`docs/cahier_des_charges.md`)
2. Analyse du sujet (`docs/analyse.md`)
3. Réalisation : dataset, notebooks reproductibles, modèle publié sur le Hub avec sa model card
4. REX (`docs/rex.md`)
5. Mémoire technique, 5 à 10 pages (`docs/memoire_technique.md`)

Rendu : fin de la 2e demi-journée. Renseigner les liens du dataset, du modèle dans la fiche projet Notion.
