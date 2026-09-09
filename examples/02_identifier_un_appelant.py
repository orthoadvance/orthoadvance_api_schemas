# -*- coding: UTF-8 -*-
"""Qui appelle, et où en est-il de ses rendez-vous.

Le cas d'usage d'un standard téléphonique : afficher la fiche avant même que
la secrétaire décroche.

    python 02_identifier_un_appelant.py 0612345678
"""

# Import from standard library
import sys

# Import from requests
import requests

# Import from orthoadvance_api_schemas
from orthoadvance_api_schemas import PatientLookupResponse

# Import from here
from config import BASE, ENTETES, TIMEOUT


def identifier(numero: str) -> PatientLookupResponse:
    """La réponse structurée, à afficher ou à trier."""
    reponse = requests.get(
        f'{BASE}/voip/incoming-call/json',
        params={'phone': numero},
        headers=ENTETES,
        timeout=TIMEOUT)
    reponse.raise_for_status()
    return PatientLookupResponse.model_validate(reponse.json())


def identifier_en_markdown(numero: str) -> str:
    """La même réponse déjà rédigée.

    À passer telle quelle à un agent conversationnel, ou à afficher dans une
    fiche : les dates y sont mises en forme, il n'y a rien à composer.
    """
    reponse = requests.get(
        f'{BASE}/voip/incoming-call/markdown',
        params={'phone': numero},
        headers=ENTETES,
        timeout=TIMEOUT)
    reponse.raise_for_status()
    return reponse.text


if __name__ == '__main__':
    numero = sys.argv[1] if len(sys.argv) > 1 else '0612345678'

    resultat = identifier(numero)
    if not resultat.patients:
        print(f'Aucun patient ne correspond à {numero}.')
    for patient in resultat.patients:
        age = f' ({patient.age} ans)' if patient.age is not None else ''
        print(f'{patient.firstname} {patient.lastname}{age} '
              f'— dossier {patient.patient_name}')
        for rdv in patient.prochains_rdvs:
            # `dtime` est un vrai datetime : on peut le formater, le comparer
            # à aujourd'hui, ou trier dessus.
            duree = (f' ({rdv.duration_minutes} min)'
                     if rdv.duration_minutes else '')
            print(f'    prochain rdv : {rdv.dtime:%d/%m/%Y à %H:%M}{duree}')
        for a_prendre in patient.rdvs_a_prendre:
            print(f'    rdv à prendre à partir du {a_prendre.from_date:%d/%m/%Y}'
                  if a_prendre.from_date else '    rdv à prendre')

    print('\n--- la même réponse, en markdown ---\n')
    print(identifier_en_markdown(numero))
