# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Ce que l'API rend sur un patient."""

# Import from standard library
from datetime import date, datetime
from typing import Optional

# Import from pydantic
from pydantic import Field

# Import from here
from .base import ApiModel


class PartnerPatient(ApiModel):
    """L'identité d'un patient, telle que la rend /users/search/small."""

    name: str = Field(
        description="Identifiant OrthoADVANCE du patient (numéro de dossier). "
                    "C'est cette valeur qui sert dans les autres appels.")
    uuid: str = Field(description='Identifiant technique stable')
    firstname: str = Field(description='Prénom')
    lastname: str = Field(description='Nom')
    birthday: Optional[str] = Field(
        default=None, description='Date de naissance (JJ/MM/AAAA)')
    sex: Optional[str] = Field(default=None, description='male ou female')
    email: Optional[str] = Field(
        default=None,
        description="L'email du patient, ou à défaut celui de son hébergeur "
                    "ou d'un proche (un parent, pour un enfant)")
    phone: Optional[str] = Field(
        default=None,
        description='Le téléphone, tel qu\'affiché dans le logiciel : le '
                    'portable du patient de préférence, à défaut un autre de '
                    'ses numéros, ou celui de son hébergeur ou d\'un proche')
    praticien_name: Optional[str] = Field(
        default=None,
        description='Le praticien du patient : son `name` dans '
                    'GET /users/praticiens/listing')


class PartnerPatientsList(ApiModel):

    results: list[PartnerPatient] = []
    count: int = Field(default=0, description='Nombre de patients rendus')


class PatientRdv(ApiModel):
    """Un rendez-vous à venir.

    Des champs, et non une phrase rédigée : de quoi afficher l'heure, trier,
    ou comparer à aujourd'hui sans avoir à reparser du texte.
    """

    dtime: datetime = Field(description='Date et heure du rendez-vous')
    duration_minutes: Optional[int] = Field(
        default=None, description='Durée approximative, en minutes')
    praticien_name: Optional[str] = Field(
        default=None,
        description='Le praticien du rendez-vous : son `name` dans '
                    'GET /users/praticiens/listing')


class PatientRdvToTake(ApiModel):
    """Un rendez-vous à prendre : pas de date, seulement une échéance à partir
    de laquelle il doit l'être."""

    from_date: Optional[date] = Field(
        default=None, description='À prendre à partir de cette date')
    praticien_name: Optional[str] = Field(
        default=None,
        description='Le praticien imposé, quand il y en a un : son `name` '
                    'dans GET /users/praticiens/listing')


class PatientLookupItem(ApiModel):
    """Un patient identifié par son numéro de téléphone, avec ses
    rendez-vous : ce qu'on veut à l'écran quand le téléphone sonne."""

    patient_name: str = Field(
        description='Identifiant OrthoADVANCE du patient')
    firstname: str
    lastname: str
    age: Optional[int] = None
    prochains_rdvs: list[PatientRdv] = []
    rdvs_a_prendre: list[PatientRdvToTake] = []


class PatientLookupResponse(ApiModel):

    patients: list[PatientLookupItem] = []
