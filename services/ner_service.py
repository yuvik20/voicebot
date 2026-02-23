import spacy
import json

nlp = spacy.load("en_core_web_sm")

def extract_entities(text: str):
    doc = nlp(text)

    entities = {}
    for ent in doc.ents:
        entities[ent.label_] = ent.text

    return json.dumps(entities)