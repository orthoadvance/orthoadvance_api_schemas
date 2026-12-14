# orthoadvance-api-schemas

Les modèles de l'**API partenaires d'OrthoADVANCE**, pour les intégrations
Python.

> ⚠️ **L'API est jeune et va évoluer.** Des champs seront ajoutés, certains
> renommés. Épinglez une version, lisez le
> [CHANGELOG](orthoadvance_api_schemas/CHANGELOG.md) avant de monter, et
> profitez-en pour rejouer vos tests d'intégration.
>
> C'est précisément l'intérêt de ces modèles : une rupture de contrat vous
> saute aux yeux au moment où vous montez de version, au lieu de ressortir en
> `KeyError` un jour de production.

## Installation

```bash
pip install git+https://github.com/orthoadvance/orthoadvance_api_schemas@0.6.0
```

Le paquet ne dépend que de `pydantic`.

Il est typé et porte le marqueur `py.typed` : mypy, pyright ou votre éditeur
lisent les annotations des modèles et vérifient votre code contre le contrat,
au lieu de tout voir en `Any`.

## Utilisation

```python
import requests
from orthoadvance_api_schemas import PartnerPatientsList

BASE = "https://<votre-cabinet>-app.orthoadvance.com/api/v1"
CLE = "oa_..."   # remise par le cabinet, affichée une seule fois

reponse = requests.get(
    f"{BASE}/users/search/small",
    params={"q": "Sara"},
    headers={"Authorization": f"Bearer {CLE}"},
    timeout=10)
reponse.raise_for_status()

resultat = PartnerPatientsList.model_validate(reponse.json())
for patient in resultat.results:
    print(patient.name, patient.firstname, patient.lastname, patient.birthday)
```

## Exemples

Quatre scripts complets dans [`examples/`](examples/) : recherche d'un patient,
identification d'un appelant, dépôt d'un document, lecture des statistiques.

## Ce que couvrent les modèles

| Modèle | Appel |
|---|---|
| `PartnerPatientsList`, `PartnerPatient` | `GET /users/search/small` |
| `PartnerPatient` | `GET /users/{name}/view` |
| `PatientLookupResponse`, `PatientLookupItem` | `GET /voip/incoming-call/json` |
| `PartnerVersion` | `GET /version` (sans clé) |
| `PartnerKeyView` | `GET /key/view` |
| `PartnerPatientsListing` | `GET /users/patients/listing` |
| `PartnerRdvsList`, `PartnerRdv` | `GET /rdvs/listing` |
| `PartnerActesList`, `PartnerActe` | `GET /actes/listing` |
| `PartnerPraticiensList`, `PartnerPraticien` | `GET /users/praticiens/listing` |
| `PartnerDocumentUpload` (corps), `PartnerDocumentAdded` (réponse) | `POST /users/{name}/communications/document/upload` |
| `PartnerStatisticItem` | `GET /statistics/listing` |
| `PartnerStatistic` | `GET /statistics/automatic/{name}/view` |
| `PartnerCaStatistic` | `GET /statistics/ca/{name}/view` |
| `PartnerRawStatistic` | `GET /statistics/raw/{name}/view` |

## Déposer un document

Le corps est un JSON, PDF compris (base64) :

```python
from orthoadvance_api_schemas import PartnerDocumentUpload

envoi = PartnerDocumentUpload.from_file(
    "facture.pdf",
    uuid="facture-2026-001",       # VOTRE identifiant : le rejouer ne duplique rien
    category="Facture",
    document_dtime=datetime.now().astimezone())

requests.post(f"{BASE}/users/185/communications/document/upload",
              data=envoi.model_dump_json(),
              headers={**entetes, "Content-Type": "application/json"})
```

## Le `type` d'une statistique est fermé

La liste donne un `type` qui est le segment de la route de vue. Il ne vaut que
`automatic`, `ca` ou `raw` — c'est le type `StatType`, et une autre valeur est
refusée à la validation :

```python
from orthoadvance_api_schemas import StatType

modeles: dict[StatType, type] = {"automatic": PartnerStatistic,
                                 "ca": PartnerCaStatistic,
                                 "raw": PartnerRawStatistic}
resultat = modeles[item.type].model_validate(reponse.json())
```

## Les dates portent leur fuseau

Les modèles refusent un `datetime` sans fuseau, dans les deux sens — c'est la
règle de la classe de base, elle vaut pour tous les champs.

```python
from datetime import datetime

datetime.now()               # ✗ pas de fuseau : refusé
datetime.now().astimezone()  # ✓
```

Une date sans fuseau est ambiguë, et l'ambiguïté ne se voit pas : elle produit
une valeur plausible, décalée d'une heure ou deux, que personne ne remarque
avant longtemps. L'API la refuse pour la même raison.

La documentation complète des appels, avec chaque paramètre, est publiée par
votre instance : `https://<votre-cabinet>-app.orthoadvance.com/api/v1/docs`.
Le CHANGELOG y est aussi : `https://<votre-cabinet>-app.orthoadvance.com/api/v1/changelog`.

## Authentification

Chaque appel porte la clé dans l'en-tête `Authorization` :

```
Authorization: Bearer oa_...
```

La clé n'ouvre que les domaines que le cabinet a cochés, et peut être
restreinte à vos adresses IP. Elle est révocable à tout moment depuis le
logiciel.
