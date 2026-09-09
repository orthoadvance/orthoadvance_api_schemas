# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""La base commune : aucune date sans fuseau, nulle part.

Une date sans fuseau est ambiguë, et l'ambiguïté ne se voit pas — elle produit
une valeur plausible, décalée d'une ou deux heures, que personne ne remarque
avant longtemps. Côté OrthoADVANCE elle a fait pire : un `ctime` sans fuseau a
rendu l'onglet Communications d'un dossier inaccessible, le tri comparant des
dates situées à une qui ne l'était pas.

La règle est donc portée par la classe de base plutôt que champ par champ :
un modèle qui gagnera un `datetime` demain sera couvert sans que personne ait
à y penser.
"""

# Import from standard library
from datetime import datetime
from typing import Any

# Import from pydantic
from pydantic import BaseModel, field_validator


NAIVE_DATETIME_MESSAGE = (
    'un datetime doit porter son fuseau horaire, par exemple '
    '2026-03-15T10:00:00+01:00 — en Python, datetime.now().astimezone() '
    'plutôt que datetime.now()')


def _check(value: Any) -> Any:
    """Refuse un datetime naive, y compris au fond d'une liste ou d'un dict."""
    if isinstance(value, datetime):
        if value.tzinfo is None:
            raise ValueError(NAIVE_DATETIME_MESSAGE)
    elif isinstance(value, (list, tuple)):
        for element in value:
            _check(element)
    elif isinstance(value, dict):
        for element in value.values():
            _check(element)
    return value


class ApiModel(BaseModel):
    """Le modèle dont héritent tous les autres."""

    @field_validator('*', mode='after')
    @classmethod
    def _reject_naive_datetimes(cls, value: Any) -> Any:
        return _check(value)
