# Changelog

Les ruptures de contrat sont signalées par ⚠️ : elles demandent une adaptation
de votre code.

## 0.4.0

- **Le paquet est typé, et le dit.** Il embarque le marqueur `py.typed` de la
  PEP 561 : mypy et les autres vérificateurs lisent désormais les annotations
  des modèles au lieu de les ignorer. Sans ce marqueur, tout ce qui venait
  d'ici arrivait en `Any` chez vous -- l'autocomplétion marchait, la
  vérification non.
- ⚠️ **`type` ne vaut plus n'importe quelle chaîne.** Le champ est un
  `Literal['automatic', 'ca', 'raw']`, exporté sous le nom `StatType` : une
  valeur hors des trois est refusée à la validation, et un vérificateur de
  types signale l'erreur avant l'exécution. Si vous transportez ce `type` dans
  vos propres structures, annotez-les avec `StatType`.

## 0.3.0

- **Les statistiques du cabinet.** `PartnerStatisticItem` pour la liste,
  `PartnerStatistic` (tableau critères × périodes), `PartnerCaStatistic`
  (chiffre d'affaires, en montants numériques) et `PartnerRawStatistic`
  (rapport markdown). La liste donne un `name` et un `type`, et `type` est le
  segment de la route qui rend la statistique :
  `GET /statistics/{type}/{name}/view`, avec `type` valant `automatic`, `ca`
  ou `raw`.
- Les trois vues prennent les mêmes paramètres : `d1`, `d2` (bornes incluses)
  et `scale` (la périodicité, utile à `automatic` seule). Les réponses
  rendent la fenêtre effectivement calculée, qui pour un tableau est alignée
  sur les bornes de la périodicité.
- Une statistique n'est lisible que si le cabinet l'a partagée avec le groupe
  « API ». Non partagée, elle n'apparaît pas dans la liste et sa vue répond
  404.

## 0.2.0

- ⚠️ **Toutes les dates portent leur fuseau.** Les modèles refusent un
  `datetime` qui n'en a pas, dans les deux sens. La règle est portée par la
  classe de base `ApiModel` : elle vaut pour tout champ ajouté par la suite.
  En Python, `datetime.now()` n'en porte pas, `datetime.now().astimezone()`
  oui.
- ⚠️ **Le dépôt de document se fait en JSON, plus en multipart.** Le corps est
  `PartnerDocumentUpload`, PDF compris (`documentb64`, en base64). Un seul
  objet à construire, que l'API valide — le contrat d'entrée n'est plus écrit
  deux fois. `PartnerDocumentUpload.depuis_fichier(chemin, uuid=...)` lit,
  encode et remplit le nom du fichier.

## 0.1.0

Première version. Modèles de `/users/search/small`, `/users/{name}/view`,
`/voip/incoming-call/json` et du dépôt de document.
