import gradio as gr
from transformers import pipeline

MODEL_ID = "datalab-comp-ynov/s07-tri-tickets-it-groupeA"  # à adapter
clf = pipeline("text-classification", model=MODEL_ID, top_k=None, truncation=True)

def scores(texte):
    res = clf(texte)
    return res[0] if isinstance(res[0], list) else res

def predict(texte):
    return {r["label"]: r["score"] for r in scores(texte)}

gr.Interface(
    fn=predict,
    inputs=gr.Textbox(lines=5, label="Texte"),
    outputs=gr.Label(label="Prédiction"),
    title="Tri automatique de tickets support IT",
    description="Classer un ticket (réseau, accès, matériel, logiciel) pour aider un service IT à le router vers la bonne équipe.",
    examples=["Le VPN coupe toutes les 5 minutes depuis la mise à jour.", "Mon clavier ne répond plus après avoir renversé du café."],
).launch()
