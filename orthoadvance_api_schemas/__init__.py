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

Toutes les dates portent leur fuseau, dans les deux sens : les modèles
refusent un `datetime` qui n'en a pas. En Python, `datetime.now()` n'en porte
pas, `datetime.now().astimezone()` oui.

Un domaine **en travaux** est servi sous `/api/v1` comme les autres, mais sa
forme n'est pas arrêtée : il peut changer sans ⚠️ tant qu'il figure dans la
rubrique « En travaux » du CHANGELOG. `/key/view` le marque `beta`, et ses
réponses portent l'en-tête `X-OrthoADVANCE-Status: beta`.
"""

from .base import ApiModel
from .documents import PartnerDocumentAdded, PartnerDocumentUpload
from .key import PartnerKeyDomain, PartnerKeyStatistic, PartnerKeyView
from .listings import (
    PartnerActe, PartnerActesList, PartnerPatientsListing,
    PartnerPatientsListItem, PartnerRdv, PartnerRdvsList)
from .nh import (
    PartnerNhContact, PartnerNhDebiteur, PartnerNhDebiteursList,
    PartnerNhEcheance, PartnerNhEcheancesList, PartnerNhPatient,
    PartnerNhReglement, PartnerNhReglementsList, PartnerNhRelanceAdd,
    PartnerNhRelanceDone, PartnerNhRelanceStop)
from .patients import (
    PartnerPatient, PartnerPatientsList, PatientLookupItem,
    PatientLookupResponse, PatientRdv, PatientRdvToTake)
from .praticiens import PartnerPraticien, PartnerPraticiensList
from .statistics import (
    PartnerCaMonth, PartnerCaStatistic, PartnerCaYear, PartnerRawStatistic,
    PartnerStatistic, PartnerStatisticCell, PartnerStatisticItem, StatType,
    TYPE_AUTOMATIC, TYPE_CA, TYPE_RAW)
from .version import PartnerVersion

__version__ = '0.6.0'

__all__ = [
    'ApiModel',
    'PartnerActe',
    'PartnerActesList',
    'PartnerCaMonth',
    'PartnerCaStatistic',
    'PartnerCaYear',
    'PartnerDocumentAdded',
    'PartnerDocumentUpload',
    'PartnerKeyDomain',
    'PartnerKeyStatistic',
    'PartnerKeyView',
    'PartnerNhContact',
    'PartnerNhDebiteur',
    'PartnerNhDebiteursList',
    'PartnerNhEcheance',
    'PartnerNhEcheancesList',
    'PartnerNhPatient',
    'PartnerNhReglement',
    'PartnerNhReglementsList',
    'PartnerNhRelanceAdd',
    'PartnerNhRelanceDone',
    'PartnerNhRelanceStop',
    'PartnerPatient',
    'PartnerPatientsList',
    'PartnerPatientsListItem',
    'PartnerPatientsListing',
    'PartnerPraticien',
    'PartnerPraticiensList',
    'PartnerRawStatistic',
    'PartnerRdv',
    'PartnerRdvsList',
    'PartnerStatistic',
    'PartnerStatisticCell',
    'PartnerStatisticItem',
    'PartnerVersion',
    'PatientLookupItem',
    'PatientLookupResponse',
    'PatientRdv',
    'PatientRdvToTake',
    'StatType',
    'TYPE_AUTOMATIC',
    'TYPE_CA',
    'TYPE_RAW',
    '__version__',
    ]
