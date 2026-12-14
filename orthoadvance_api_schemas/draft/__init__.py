# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Les modèles des domaines en brouillon, servis sous `/api/draft`.

**Pas de contrat ici.** Un domaine en brouillon peut changer de forme d'une
version à l'autre sans être marqué ⚠️ dans le CHANGELOG, ni même disparaître.
Ses modèles ne sont pas exportés par `orthoadvance_api_schemas` : on les
importe depuis leur module, `orthoadvance_api_schemas.draft.nh` par exemple,
pour que ce choix se lise dans votre code. Le jour où un domaine passe sous
`/api/v1`, ses modèles remontent dans le paquet, et le CHANGELOG le dit.
"""
