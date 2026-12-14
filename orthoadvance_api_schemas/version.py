# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""La version du contrat que rend une instance."""

# Import from pydantic
from pydantic import Field

# Import from here
from .base import ApiModel


class PartnerVersion(ApiModel):

    version: str = Field(
        description="La version d'orthoadvance_api_schemas que l'instance "
                    "applique. Comparez-la à celle que vous avez épinglée : "
                    "ce qui les sépare est dans le CHANGELOG.")
