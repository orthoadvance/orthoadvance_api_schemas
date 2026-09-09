# -*- coding: UTF-8 -*-
# Copyright (C) 2026 Agicia <contact@agicia.com>
#
# All rights reserved.

"""Le dépôt d'un document : ce qu'on envoie, et ce que l'API rend."""

# Import from standard library
from base64 import b64encode
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

# Import from pydantic
from pydantic import Field, field_validator

# Import from here
from .base import ApiModel


class PartnerDocumentUpload(ApiModel):
    """Le corps d'un dépôt de document, envoyé en JSON.

    Le PDF voyage en base64 dans `documentb64` plutôt qu'en multipart : le
    corps est alors un seul objet, celui-ci, que vous construisez et que
    l'API valide — sans que le contrat d'entrée soit écrit deux fois.

    Le patient n'est pas ici : il désigne la ressource visée et vit dans
    l'URL, `/users/{name}/communications/document/upload`.

    Construire ce modèle d'abord fait échouer un envoi mal formé chez vous,
    sur le champ fautif, plutôt que de vous renvoyer un 422 après avoir
    transmis le document pour rien.
    """

    documentb64: str = Field(
        description='Le PDF encodé en base64')
    filename: str = Field(
        default='document.pdf',
        description='Nom du fichier, tel qu\'il apparaîtra dans le dossier')
    uuid: str = Field(
        description="Votre identifiant du document. C'est lui qui rend le "
                    "dépôt idempotent : renvoyer le même ne crée pas de "
                    "doublon. Donnez l'identifiant du document dans VOTRE "
                    "système, pas une valeur tirée au hasard à chaque essai.")
    title: Optional[str] = Field(default=None, description='Libellé du document')
    category: Optional[str] = Field(
        default=None,
        description="Libellé d'une catégorie du cabinet. Une catégorie "
                    'inconnue est refusée, pas ignorée.')
    document_dtime: Optional[datetime] = Field(
        default=None,
        description='Date du document, avec son fuseau '
                    '(2026-03-15T10:00:00+01:00). Une date sans fuseau est '
                    "refusée, ici comme par l'API. Sans date, celle du dépôt "
                    'est utilisée.')

    @field_validator('documentb64')
    @classmethod
    def _require_content(cls, value: str) -> str:
        if not value.strip():
            raise ValueError('documentb64 est vide')
        return value


    @classmethod
    def from_file(cls, path: Any, **kw: Any) -> 'PartnerDocumentUpload':
        """Construit l'envoi à partir d'un chemin : lit, encode, remplit le
        nom du fichier."""
        path = Path(path)
        kw.setdefault('filename', path.name)
        return cls(documentb64=b64encode(path.read_bytes()).decode('ascii'),
                   **kw)


class PartnerDocumentAdded(ApiModel):

    uuid: str = Field(
        description="L'identifiant fourni par l'appelant, tel qu'il l'a envoyé")
    created: bool = Field(
        description='False si le document était déjà là : rien n\'a été créé. '
                    "Renvoyer deux fois le même identifiant ne crée pas de "
                    'doublon.')
    patient: str = Field(description='Identifiant du patient')
