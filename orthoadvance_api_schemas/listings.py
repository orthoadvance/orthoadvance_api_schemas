# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Les patients, les rendez-vous et les actes, en données brutes.

Des identifiants et des valeurs, pas des libellés : `patient_name` se résout
avec /users/{name}/view, `praticien_name` et `receveur_name` avec
/users/praticiens/listing. La période est de 7 jours au plus : pour davantage,
découpez en semaines.
"""

# Import from standard library
from datetime import date, datetime
from typing import Optional

# Import from pydantic
from pydantic import Field

# Import from here
from .base import ApiModel


class PartnerRdv(ApiModel):
    """Un rendez-vous patient, non annulé."""

    uuid: str = Field(description='Identifiant technique stable')
    patient_name: str = Field(
        description='Le patient : son `name` dans /users/{name}/view')
    dtime: datetime = Field(description='Date et heure du rendez-vous')
    duration_minutes: Optional[int] = Field(
        default=None, description='Durée prévue, en minutes')
    praticien_name: Optional[str] = Field(
        default=None,
        description='Le praticien : son `name` dans '
                    'GET /users/praticiens/listing')
    ctime: Optional[datetime] = Field(
        default=None, description='Création du rendez-vous')
    mtime: Optional[datetime] = Field(
        default=None, description='Dernière modification')


class PartnerRdvsList(ApiModel):

    d1: date = Field(description='Début de la période, inclus')
    d2: date = Field(description='Fin de la période, incluse')
    results: list[PartnerRdv] = []
    count: int = Field(default=0, description='Nombre de rendez-vous rendus')


class PartnerActe(ApiModel):
    """Un acte facturé sur la période : validé ou pré-validé, daté comme dans
    la vue « Facturé Période » du logiciel (pour un traitement, une période
    est facturée à sa date de fin, la première parfois à sa date de début,
    selon le réglage du cabinet)."""

    uuid: str = Field(description='Identifiant technique stable')
    patient_name: str = Field(
        description='Le patient : son `name` dans /users/{name}/view')
    title: str = Field(description="Libellé de l'acte")
    code: Optional[str] = Field(
        default=None, description="Code de l'acte (ex: TO 90)")
    acte_date: date = Field(description="Date de l'acte")
    acte_date_end: Optional[date] = Field(
        default=None, description="Fin de la période, pour un traitement")
    amount: float = Field(description='Montant, dans la devise du cabinet')
    receveur_name: Optional[str] = Field(
        default=None,
        description='Le praticien receveur : son `name` dans '
                    'GET /users/praticiens/listing')


class PartnerActesList(ApiModel):

    d1: date = Field(description='Début de la période, inclus')
    d2: date = Field(description='Fin de la période, incluse')
    results: list[PartnerActe] = []
    count: int = Field(default=0, description="Nombre d'actes rendus")


class PartnerPatientsListItem(ApiModel):
    """Un patient au dossier ouvert : les champs que l'API lit sans ouvrir le
    dossier. Le reste (téléphone fixe, praticien, contacts d'un proche) est
    sur /users/{name}/view."""

    name: str = Field(
        description="Identifiant OrthoADVANCE du patient (numéro de dossier), "
                    "celui des autres appels. C'est aussi le curseur de "
                    "pagination.")
    uuid: str = Field(description='Identifiant technique stable')
    firstname: str = Field(description='Prénom')
    lastname: str = Field(description='Nom')
    birthday: Optional[date] = Field(default=None,
                                     description='Date de naissance')
    email: Optional[str] = Field(
        default=None, description="L'email du dossier lui-même")
    portable: Optional[str] = Field(
        default=None, description='Le portable du dossier lui-même')
    mtime: Optional[datetime] = Field(
        default=None, description='Dernière modification du dossier')


class PartnerPatientsListing(ApiModel):
    """Une page de patients modifiés dans la fenêtre [mtime_from, mtime_to].

    Premier import : sans `mtime_from`. Passez `mtime_to` et `after` rendus
    tels quels à l'appel suivant, jusqu'à ce que `after` vaille None.
    Synchronisation suivante : `mtime_from` = le `mtime_to` de la précédente.
    Un dossier archivé ou supprimé n'est jamais rendu.
    """

    mtime_from: Optional[datetime] = None
    mtime_to: datetime = Field(
        description="Fin de la fenêtre, fixée au premier appel : à renvoyer "
                    "pour les pages suivantes, puis comme mtime_from de la "
                    "prochaine synchronisation")
    after: Optional[str] = Field(
        default=None,
        description="Le curseur de la page suivante, None à la dernière")
    results: list[PartnerPatientsListItem] = []
    count: int = Field(default=0, description='Nombre de patients de la page')
