# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Ce que la clé ouvre, telle que le cabinet l'a réglée.

De quoi diagnostiquer un 403 ou un 404 sans appeler le cabinet : un domaine
fermé, une statistique non partagée se lisent ici, et ce qui manque se demande
au cabinet en le nommant.
"""

# Import from standard library
from typing import Optional

# Import from pydantic
from pydantic import Field

# Import from here
from .base import ApiModel
from .statistics import PartnerStatisticItem


class PartnerKeyDomain(ApiModel):

    name: str = Field(description='Identifiant du domaine (ex: voip)')
    title: str = Field(description='Libellé que le cabinet voit en cochant')
    open: bool = Field(
        description="Le cabinet a ouvert ce domaine à la clé. Fermé, ses "
                    "routes répondent 403.")
    beta: bool = Field(
        default=False,
        description="Domaine en travaux : ses routes et ses modèles peuvent "
                    "encore changer sans ⚠️. Ses réponses portent l'en-tête "
                    "`X-OrthoADVANCE-Status: beta`.")


class PartnerKeyStatistic(PartnerStatisticItem):

    shared: bool = Field(
        description="Le cabinet a partagé la statistique avec le groupe "
                    "« API ». Non partagée, elle n'est pas dans "
                    "/statistics/listing et sa vue répond 404.")


class PartnerKeyView(ApiModel):

    title: str = Field(description='Le nom de la clé dans le logiciel')
    domains: list[PartnerKeyDomain] = []
    statistics: list[PartnerKeyStatistic] = Field(
        default=[],
        description="Toutes les statistiques que l'API sait rendre, "
                    "partagées ou non")
    rate_limit: Optional[int] = Field(
        default=None,
        description="Appels autorisés par minute, None s'il n'y a pas de "
                    "limite")
