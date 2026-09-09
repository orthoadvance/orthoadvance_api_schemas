# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Les modèles de l'API partenaires d'OrthoADVANCE.

Ils décrivent ce que l'API rend, champ par champ. Les importer plutôt que de
lire des dictionnaires donne l'autocomplétion, et surtout : quand l'API change,
la rupture apparaît là où votre code la lit, au lieu de ressortir en KeyError
un jour de production.

L'API est jeune et **va évoluer**. Épinglez une version, lisez le CHANGELOG
avant de monter, et testez votre intégration à cette occasion.
"""

from .documents import PartnerDocumentAdded
from .patients import (
    PartnerPatient, PartnerPatientsList, PatientLookupItem,
    PatientLookupResponse, PatientRdv, PatientRdvToTake)

__version__ = '0.1.0'

__all__ = [
    'PartnerDocumentAdded',
    'PartnerPatient',
    'PartnerPatientsList',
    'PatientLookupItem',
    'PatientLookupResponse',
    'PatientRdv',
    'PatientRdvToTake',
    '__version__',
    ]
