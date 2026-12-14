# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Ce que l'API rend sur les praticiens du cabinet."""

# Import from pydantic
from pydantic import Field

# Import from here
from .base import ApiModel


class PartnerPraticien(ApiModel):
    """Un praticien ou un collaborateur du cabinet : ceux à qui un
    rendez-vous peut être attribué."""

    name: str = Field(
        description="Identifiant OrthoADVANCE du praticien. C'est la valeur "
                    "que portent les rendez-vous (`praticien_name`).")
    uuid: str = Field(description='Identifiant technique stable')
    firstname: str = Field(description='Prénom')
    lastname: str = Field(description='Nom')
    title: str = Field(description='Nom affiché dans le logiciel')


class PartnerPraticiensList(ApiModel):

    results: list[PartnerPraticien] = []
    count: int = Field(default=0, description='Nombre de praticiens rendus')
