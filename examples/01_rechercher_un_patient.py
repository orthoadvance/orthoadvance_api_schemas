# -*- coding: UTF-8 -*-
"""Retrouver un patient par son nom, son téléphone ou son e-mail.

    python 01_rechercher_un_patient.py Sara
"""

# Import from standard library
import sys

# Import from requests
import requests

# Import from orthoadvance_api_schemas
from orthoadvance_api_schemas import PartnerPatientsList

# Import from here
from config import BASE, ENTETES, TIMEOUT


def rechercher(recherche: str, limite: int = 20) -> PartnerPatientsList:
    params: dict[str, str | int] = {'q': recherche, 'limit': limite}
    reponse = requests.get(
        f'{BASE}/users/search/small',
        params=params,
        headers=ENTETES,
        timeout=TIMEOUT)
    reponse.raise_for_status()
    # model_validate plutôt que reponse.json() : si l'API change, l'erreur
    # tombe ici, sur une ligne qui la nomme, plutôt qu'en KeyError trois
    # fonctions plus loin.
    return PartnerPatientsList.model_validate(reponse.json())


if __name__ == '__main__':
    recherche = sys.argv[1] if len(sys.argv) > 1 else 'Sara'
    resultat = rechercher(recherche)
    print(f'{resultat.count} patient(s) pour « {recherche} »\n')
    for patient in resultat.results:
        naissance = patient.birthday or 'date de naissance inconnue'
        print(f'  [{patient.name}] {patient.firstname} {patient.lastname} '
              f'— {naissance}')
