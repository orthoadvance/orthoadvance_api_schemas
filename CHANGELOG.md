# Changelog

Les ruptures de contrat sont signalées par ⚠️ : elles demandent une adaptation
de votre code.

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
