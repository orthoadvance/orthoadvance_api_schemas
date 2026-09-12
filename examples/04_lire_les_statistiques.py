# -*- coding: UTF-8 -*-
"""Lister les statistiques ouvertes à votre clé, et les lire.

    python 04_lire_les_statistiques.py            # les douze derniers mois
    python 04_lire_les_statistiques.py 2026-01-01 2026-06-30

Une statistique n'apparaît ici que si le cabinet l'a partagée avec le groupe
« API » (onglet Partage de la statistique, dans son logiciel). Une liste vide
veut dire que ce partage n'a pas encore été fait, pas que la clé est mauvaise.
"""

# Import from standard library
import sys
from datetime import date, timedelta

# Import from requests
import requests

# Import from orthoadvance_api_schemas
from orthoadvance_api_schemas import (
    PartnerCaStatistic, PartnerRawStatistic, PartnerStatistic,
    PartnerStatisticItem, StatType, TYPE_AUTOMATIC, TYPE_CA, TYPE_RAW)

# Import from here
from config import BASE, ENTETES, TIMEOUT


# Les trois familles n'ont pas un modèle commun : ce qu'elles rendent n'a pas
# la même forme. L'union les réunit le temps du transport, et `isinstance`
# rend ensuite le modèle précis, avec ses champs.
Statistique = PartnerStatistic | PartnerCaStatistic | PartnerRawStatistic


def lister() -> list[PartnerStatisticItem]:
    reponse = requests.get(f'{BASE}/statistics/listing',
                           headers=ENTETES, timeout=TIMEOUT)
    reponse.raise_for_status()
    return [PartnerStatisticItem.model_validate(item)
            for item in reponse.json()]


def lire(item: PartnerStatisticItem, d1: date, d2: date,
         scale: str = 'month') -> Statistique:
    """Lit une statistique. Le `type` de la liste EST le segment de l'URL."""
    reponse = requests.get(
        f'{BASE}/statistics/{item.type}/{item.name}/view',
        params={'d1': d1.isoformat(), 'd2': d2.isoformat(), 'scale': scale},
        headers=ENTETES,
        timeout=TIMEOUT)
    reponse.raise_for_status()
    modeles: dict[StatType, type[Statistique]] = {
        TYPE_AUTOMATIC: PartnerStatistic,
        TYPE_CA: PartnerCaStatistic,
        TYPE_RAW: PartnerRawStatistic}
    return modeles[item.type].model_validate(reponse.json())


def afficher(resultat: Statistique) -> None:
    print(f'\n=== {resultat.title} ({resultat.type})')
    if isinstance(resultat, PartnerCaStatistic):
        for annee in resultat.years:
            mois = ', '.join(f'{m.month:02d}: {m.amount:.2f}'
                             for m in annee.months)
            print(f'  {annee.year} — total {annee.total:.2f} '
                  f'({resultat.currency})\n    {mois}')
    elif isinstance(resultat, PartnerRawStatistic):
        print(resultat.markdown)
    else:
        # La fenêtre rendue est alignée sur la périodicité : elle n'est pas
        # forcément celle demandée, et c'est elle qui décrit les colonnes.
        print(f'  fenêtre calculée : {resultat.d1} → {resultat.d2} '
              f'({resultat.scale})')
        for ligne in resultat.lines:
            print('  ' + ' | '.join(
                f'{cellule.value}{cellule.post_value or ""}'
                for cellule in ligne))


if __name__ == '__main__':
    if len(sys.argv) > 2:
        debut, fin = date.fromisoformat(sys.argv[1]), date.fromisoformat(sys.argv[2])
    else:
        fin = date.today()
        debut = fin - timedelta(days=365)

    statistiques = lister()
    if not statistiques:
        sys.exit('Aucune statistique partagée avec le groupe « API ».')

    print(f'{len(statistiques)} statistique(s) ouverte(s) à cette clé :')
    for item in statistiques:
        print(f'  [{item.type}] {item.name} — {item.title}')

    for item in statistiques:
        afficher(lire(item, debut, fin))
