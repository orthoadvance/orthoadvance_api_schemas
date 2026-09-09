# -*- coding: UTF-8 -*-
"""Les réglages communs aux exemples.

Renseignez-les par variables d'environnement plutôt qu'en dur : une clé d'API
recopiée dans un fichier finit dans un dépôt.

    export ORTHOADVANCE_CABINET=dev
    export ORTHOADVANCE_CLE=oa_...
"""

# Import from standard library
import os
import sys


CABINET = os.environ.get('ORTHOADVANCE_CABINET', '')
CLE = os.environ.get('ORTHOADVANCE_CLE', '')

if not CABINET or not CLE:
    sys.exit(
        "Renseignez ORTHOADVANCE_CABINET (le code de votre cabinet) et "
        "ORTHOADVANCE_CLE (la clé remise par le cabinet).")

BASE = f'https://{CABINET}-app.orthoadvance.com/api/v1'
ENTETES = {'Authorization': f'Bearer {CLE}'}

# Les appels sont rapides ; un délai borné évite qu'un incident réseau bloque
# votre traitement.
TIMEOUT = 10
