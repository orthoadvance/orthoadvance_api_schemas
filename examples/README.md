# Exemples

Trois scripts, à lire dans l'ordre. Ils utilisent les modèles du paquet plutôt
que des dictionnaires bruts : si l'API change, l'erreur tombe sur la ligne qui
la nomme.

## Installation

```bash
pip install git+https://github.com/orthoadvance/orthoadvance_api_schemas requests
```

## Réglages

```bash
export ORTHOADVANCE_CABINET=dev        # le code de votre cabinet
export ORTHOADVANCE_CLE=oa_...         # la clé remise par le cabinet
```

La clé n'est affichée qu'une fois, à sa création : le cabinet ne peut pas vous
la relire, seulement en émettre une nouvelle.

## Les scripts

| | |
|---|---|
| `01_rechercher_un_patient.py Sara` | Cherche par nom, téléphone ou e-mail |
| `02_identifier_un_appelant.py 0612345678` | Qui appelle, et ses rendez-vous — en JSON et en markdown |
| `03_deposer_un_document.py 185 facture.pdf` | Dépose un PDF, et montre que le rejeu ne duplique rien |

Chaque appel n'aboutit que si le cabinet a coché le domaine correspondant sur
votre clé — sinon la réponse est un `403`.
