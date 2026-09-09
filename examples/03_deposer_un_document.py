# -*- coding: UTF-8 -*-
"""Déposer un PDF dans le dossier d'un patient.

Envoyez la date du document **avec son fuseau** (ISO 8601 :
`2026-03-15T10:00:00+01:00`). `datetime.now()` seul n'en porte pas ;
`datetime.now().astimezone()` oui.

Le dépôt est idempotent : c'est *vous* qui fournissez l'identifiant du
document. Rejouer un envoi -- réseau coupé, file d'attente relancée -- ne crée
pas de doublon dans le dossier, la réponse dit simplement `created: false`.
Donnez donc l'identifiant du document dans *votre* système, pas une valeur
tirée au hasard à chaque tentative.

    python 03_deposer_un_document.py 185 facture.pdf
"""

# Import from standard library
from datetime import datetime
from pathlib import Path
import sys

# Import from requests
import requests

# Import from orthoadvance_api_schemas
from orthoadvance_api_schemas import PartnerDocumentAdded, PartnerDocumentUpload

# Import from here
from config import BASE, ENTETES, TIMEOUT


def deposer(patient: str, chemin: Path, identifiant: str,
            titre: str | None = None,
            categorie: str | None = None,
            date_document: datetime | None = None) -> PartnerDocumentAdded:
    # Le corps est le modèle : construit ici, il échoue chez vous sur le champ
    # fautif plutôt qu'en 422 après avoir transmis le document pour rien.
    envoi = PartnerDocumentUpload.from_file(
        chemin,
        uuid=identifiant,
        title=titre,
        category=categorie,
        document_dtime=date_document)

    reponse = requests.post(
        f'{BASE}/users/{patient}/communications/document/upload',
        data=envoi.model_dump_json(),
        headers={**ENTETES, 'Content-Type': 'application/json'},
        timeout=TIMEOUT)
    reponse.raise_for_status()
    return PartnerDocumentAdded.model_validate(reponse.json())


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit('usage : python 03_deposer_un_document.py <dossier> <fichier.pdf>')
    patient, chemin = sys.argv[1], Path(sys.argv[2])

    resultat = deposer(
        patient, chemin,
        identifiant=f'demo-{chemin.stem}',
        titre='Facture',
        categorie='Facture',
        # astimezone() situe la date : sans fuseau, elle serait ambiguë.
        date_document=datetime.now().astimezone())
    if resultat.created:
        print(f'Document déposé dans le dossier {resultat.patient}.')
    else:
        print('Ce document était déjà déposé : rien n\'a été créé.')

    # La preuve : le même envoi, rejoué, ne duplique rien.
    rejeu = deposer(patient, chemin, identifiant=f'demo-{chemin.stem}')
    print(f'Rejeu → created={rejeu.created}')
