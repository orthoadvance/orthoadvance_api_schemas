# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Ce que l'API rend sur les statistiques du cabinet.

Trois familles, trois modèles, une seule façon de les demander : la liste
donne un `name` et un `type`, et `type` est le segment de la route qui rend la
statistique — `GET /statistics/{type}/{name}/view`. Les trois vues prennent
les mêmes paramètres, `d1`, `d2` et `scale`.

Les familles ne partagent pas un modèle unique parce qu'elles ne rendent pas
la même chose : un tableau critères × périodes, des montants mois par mois, un
document markdown. Un modèle commun aurait eu un contenu dont la forme dépend
du `type` — c'est-à-dire un contrat qui ne dit rien.
"""

# Import from standard library
from datetime import date
from typing import Literal

# Import from pydantic
from pydantic import Field

# Import from here
from .base import ApiModel


# Les valeurs de `type` : ce sont les segments d'URL des trois routes de vue.
# Lues dans la liste, elles se recopient dans le chemin, sans table de
# correspondance à tenir.
#
# Un Literal et non `str` : les trois valeurs sont fermées -- il n'y a que
# trois routes de vue -- et l'écrire ici les fait vérifier des deux côtés. Une
# quatrième famille se signalera comme une erreur de typage chez nous, à
# l'endroit qui la produit, plutôt que comme une URL en 404 chez le
# prestataire.
StatType = Literal['automatic', 'ca', 'raw']

TYPE_AUTOMATIC: StatType = 'automatic'
TYPE_CA: StatType = 'ca'
TYPE_RAW: StatType = 'raw'


class PartnerStatisticItem(ApiModel):
    """Une statistique dans la liste."""

    name: str = Field(
        description="Identifiant de la statistique (ex: stat-nb-rdvs). C'est "
                    'cette valeur qui sert dans la route de vue.')
    title: str = Field(description='Libellé affiché dans le logiciel')
    type: StatType = Field(
        description="'automatic', 'ca' ou 'raw' — le segment de la route qui "
                    'la rend : /statistics/{type}/{name}/view. Toute '
                    'statistique listée est lisible.')


class PartnerStatisticCell(ApiModel):
    """Une cellule du tableau."""

    value: str | int | float = Field(description='La valeur de la cellule')
    post_value: str | None = Field(
        default=None,
        description="L'unité, quand la ligne en a une ('%' pour un taux).")


class PartnerStatistic(ApiModel):
    """Un tableau critères × périodes.

    `lines` a la forme du tableau affiché dans le logiciel : la première ligne
    porte les en-têtes de colonnes (les périodes), la première cellule de
    chaque ligne suivante porte le libellé du critère, et la dernière ligne
    les totaux.
    """

    name: str
    title: str
    description: str = ''
    type: StatType = TYPE_AUTOMATIC
    d1: date = Field(
        description='Début de la fenêtre réellement calculée. Elle est '
                    'alignée sur les bornes de la périodicité : demander du '
                    '15/01 au 20/03 en « Mois » rend janvier, février et mars '
                    'entiers.')
    d2: date = Field(description='Fin de la fenêtre calculée, incluse')
    scale: str = Field(description='La périodicité effectivement employée')
    lines: list[list[PartnerStatisticCell]] = []


class PartnerCaMonth(ApiModel):
    """Le chiffre d'affaires d'un mois."""

    month: int = Field(
        description='1 pour janvier, 12 pour décembre. Un numéro plutôt '
                    "qu'une position dans une liste : une erreur d'indice ne "
                    'se voit pas, un mois faux non plus.')
    amount: float = Field(description='Montant, dans la devise du cabinet')


class PartnerCaYear(ApiModel):
    """Une année de chiffre d'affaires, mois par mois."""

    year: int
    months: list[PartnerCaMonth] = []
    total: float = Field(
        description='Total des mois rendus — donc de la seule partie de '
                    "l'année que la période demandée recouvre, pas de "
                    "l'année civile.")


class PartnerCaStatistic(ApiModel):
    """Le chiffre d'affaires : des montants, pas un tableau.

    Sa propre route et son propre modèle, parce que ce n'est pas la même
    chose qu'une statistique en tableau : celle-ci croise des critères et des
    périodes, le CA croise les mois et les années.

    Les montants sont des nombres. La page du logiciel affiche « 1 234,56 € »
    et une variation en pourcentage ; les mettre dans un contrat externe
    obligerait à reparser du texte mis en forme pour une langue et une devise
    qu'il faudrait deviner.
    """

    name: str
    title: str
    description: str = ''
    type: StatType = TYPE_CA
    currency: str = Field(
        description="Code ISO 4217 numérique du cabinet ('978' pour l'euro). "
                    "Les montants n'ont pas de sens sans lui, et un "
                    'prestataire sert plusieurs cabinets.')
    d1: date = Field(description='Début de la période demandée, inclus')
    d2: date = Field(description='Fin de la période demandée, incluse')
    years: list[PartnerCaYear] = Field(
        default=[],
        description='Les mois rendus vont de celui de d1 à celui de d2 '
                    "inclus : une année n'est donc pas forcément complète.")


class PartnerRawStatistic(ApiModel):
    """Un rapport brut : un document markdown, pas un tableau.

    Le rapport peut être tronqué s'il rencontre trop de données sur la
    période ; il le dit alors lui-même, en toutes lettres, dans son markdown.
    """

    name: str
    title: str
    description: str = ''
    type: StatType = TYPE_RAW
    d1: date = Field(description='Début de la période demandée, inclus')
    d2: date = Field(description='Fin de la période demandée, incluse')
    markdown: str = Field(description='Le rapport, en markdown')
