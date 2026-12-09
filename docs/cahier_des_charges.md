# Cahier des charges · S07 Tri automatique de tickets support IT

- **Groupe** :
- **Membres** :
- **Validé par le directeur de labo le** :

## Contexte
Un service IT reçoit des centaines de tickets et perd du temps à les répartir entre les équipes.

## Objectif
Fine-tuner un modèle qui classe un ticket dans la bonne catégorie (réseau, accès, matériel, logiciel).

## Périmètre
| Dans le périmètre | Hors périmètre |
|---|---|
| 4 catégories, dataset créé par le groupe (300 tickets environ), publication du dataset | Réponse automatique au ticket, connexion à un outil de ticketing |

## Données
Dataset créé par le groupe : environ 300 tickets fictifs ou anonymisés (`data/tickets.csv`, colonnes `text` et `label`), répartis équitablement entre les 4 catégories et entre les membres. Publié sur le Hub avec sa dataset card.

## Solution technique
| | |
|---|---|
| Modèle de base | `almanach/camembert-base` |
| Techniques | Trainer |
| Métrique | F1 macro |
| Démo | Space optionnel |

## Critères de réussite
- [ ] F1 macro ≥ 0,80
- [ ] Dataset publié sur le Hub avec sa dataset card

## Découpage
| Demi-journée | Contenu |
|---|---|
| 1 | Analyse du sujet et validation du cahier des charges, rédaction des tickets (répartis entre les membres), publication du dataset |
| 2 | Fine-tuning, évaluation, model card, publication, REX et mémoire technique |

## Points d'attention
- Un dataset écrit par 3 personnes a un style limité : en parler dans les limites du modèle.

## Répartition des rôles
| Membre | Rôle principal | Notebook / fichier |
|---|---|---|
| | | |
| | | |
| | | |
