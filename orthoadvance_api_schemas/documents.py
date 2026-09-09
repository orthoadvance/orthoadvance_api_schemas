# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Ce que l'API rend au dépôt d'un document."""

# Import from pydantic
from pydantic import BaseModel, Field


class PartnerDocumentAdded(BaseModel):

    uuid: str = Field(
        description="L'identifiant fourni par l'appelant, tel qu'il l'a envoyé")
    created: bool = Field(
        description='False si le document était déjà là : rien n\'a été créé. '
                    "Renvoyer deux fois le même identifiant ne crée pas de "
                    'doublon.')
    patient: str = Field(description='Identifiant du patient')
