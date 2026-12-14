# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Notes d'honoraires : impayés, débiteurs, règlements et relances.

**En travaux.** Servi sous `/api/v1/nh`, domaines `nh` (lecture) et
`nh-write` (inscrire une relance, stopper une relance). Tant que le domaine
est en travaux, ces modèles peuvent changer d'une version à l'autre sans ⚠️ :
voir la rubrique « En travaux » du CHANGELOG.
"""

# Import from standard library
from datetime import date, datetime
from typing import Literal, Optional

# Import from pydantic
from pydantic import Field

# Import from here
from .base import ApiModel


class PartnerNhContact(ApiModel):
    """Une personne à joindre : le payeur d'une échéance, souvent un parent."""

    name: str = Field(description='Son `name` dans /users/{name}/view')
    firstname: str = ''
    lastname: str = ''
    email: Optional[str] = Field(
        default=None,
        description="Absent si le cabinet l'a marqué incorrect")
    portable: Optional[str] = None
    phone: Optional[str] = Field(default=None, description='Fixe')


class PartnerNhPatient(ApiModel):
    """Un patient dont une échéance est due."""

    name: str = Field(description='Son `name` dans /users/{name}/view')
    firstname: str = ''
    lastname: str = ''
    birthday: Optional[date] = None


class PartnerNhDebiteur(ApiModel):
    """Un payeur qui doit de l'argent, et pour quels patients.

    Les dettes sont regroupées par payeur et non par patient : deux enfants
    d'une même famille ne font qu'une relance.
    """

    payer: PartnerNhContact
    patients: list[PartnerNhPatient] = []
    due_amount: float = Field(
        description='Reste dû par le payeur, en retard, dans la devise du '
                    'cabinet. Hors parts caisse et mutuelle.')
    overdue_since: date = Field(
        description='Date due de la plus ancienne échéance en retard')
    echeances_count: int
    last_relance: Optional[datetime] = Field(
        default=None,
        description='Dernière relance enregistrée sur ces échéances, par le '
                    'cabinet ou par le prestataire, quel qu’en soit le canal')
    payment_url: Optional[str] = Field(
        default=None,
        description='Le portail patient du cabinet, où le payeur se connecte '
                    'pour régler en ligne. Absent si le cabinet ne propose '
                    'pas le paiement en ligne à ce payeur.')


class PartnerNhDebiteursList(ApiModel):

    results: list[PartnerNhDebiteur] = []
    count: int = Field(default=0, description='Nombre de payeurs rendus')
    total: int = Field(
        default=0, description='Nombre de payeurs au total, toutes pages')


class PartnerNhEcheance(ApiModel):
    """Une échéance impayée : la ligne d'une note d'honoraires."""

    uuid: str = Field(description='Identifiant technique stable')
    patient_name: str = Field(
        description='Le patient : son `name` dans /users/{name}/view')
    payer_name: Optional[str] = Field(
        default=None, description='Le payeur : son `name`')
    title: str = Field(default='', description="Libellé de l'acte")
    acte_date: Optional[date] = None
    expected_date: Optional[date] = Field(
        default=None, description='Date à laquelle elle est due')
    amount: float = Field(description="Montant de l'acte")
    due_amount: float = Field(
        description='Reste dû par le patient (hors caisse et mutuelle)')
    relance_count: int = Field(
        default=0, description='Relances déjà faites par le cabinet')
    last_relance: Optional[datetime] = None


class PartnerNhEcheancesList(ApiModel):

    results: list[PartnerNhEcheance] = []
    count: int = Field(default=0, description="Nombre d'échéances rendues")


class PartnerNhReglement(ApiModel):
    """Un règlement reçu d'un patient ou d'un payeur, hors organismes."""

    uuid: str = Field(description='Identifiant technique stable')
    payment_date: Optional[date] = Field(
        default=None, description='Date du règlement')
    amount: float
    payment_way: str = Field(
        description='Code du moyen de paiement (cb, cheque, esp, vir...)')
    payment_way_title: str = ''
    payer_name: Optional[str] = None
    patient_name: Optional[str] = None
    echeances: list[str] = Field(
        default=[], description='uuid des échéances réglées')
    cancelled: bool = False


class PartnerNhReglementsList(ApiModel):

    d1: date
    d2: date
    results: list[PartnerNhReglement] = []
    count: int = 0


class PartnerNhRelanceAdd(ApiModel):
    """Une relance faite par le prestataire, à inscrire au dossier."""

    type_relance: Literal['email', 'sms', 'phone', 'phone2', 'poste',
                          'comment'] = Field(
        description="Le canal : `phone2` pour un message laissé sur "
                    "répondeur, `comment` pour une simple note (elle ne "
                    "compte pas comme une relance faite).")
    comment: str = Field(
        min_length=1,
        description='Ce qui a été envoyé ou dit, lu par le cabinet')
    next_date: Optional[date] = Field(
        default=None, description='Date de prochaine relance prévue')


class PartnerNhRelanceStop(ApiModel):
    """Stopper la relance : le cabinet la retrouve dans ses relances bloquées."""

    comment: str = Field(
        min_length=1,
        description='Pourquoi on ne relance plus (contestation, accord '
                    'trouvé...), lu par le cabinet')


class PartnerNhRelanceDone(ApiModel):

    echeances: list[str] = Field(
        default=[], description='uuid des échéances modifiées')
    count: int = 0
