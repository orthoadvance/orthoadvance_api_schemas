# Changelog

Les ruptures de contrat sont signalées par ⚠️ : elles demandent une adaptation
de votre code.

## 0.6.0

- ⚠️ **Tout ce qui concerne une personne est sous `/users`.**
  `GET /patients/listing` devient `GET /users/patients/listing`, et
  `GET /praticiens/listing` devient `GET /users/praticiens/listing`. Les
  modèles ne changent pas.
- **Une section par domaine dans `/api/v1/docs`** : `users`, `praticiens`,
  `rdvs`, `actes`, `nh`, `statistiques`, `voip` et `key`, au lieu d'une seule
  section `partners`. Un client généré depuis le schéma OpenAPI range ses
  méthodes de la même façon.
- **Les domaines en travaux.** Un domaine dont la forme n'est pas arrêtée est
  servi sous `/api/v1` comme les autres, mais il **n'est pas encore un
  contrat** : ses routes et ses modèles peuvent changer d'une version à
  l'autre sans ⚠️, tant qu'il figure dans la rubrique « En travaux »
  ci-dessous. Le jour où il en sort, une entrée le dit. On le reconnaît :
  - à « En travaux » en tête du résumé de ses routes dans `/api/v1/docs`, et
    à `x-status: beta` dans le schéma OpenAPI ;
  - à l'en-tête `X-OrthoADVANCE-Status: beta` sur ses réponses ;
  - à `beta` sur son domaine dans `GET /key/view` : `PartnerKeyDomain` gagne
    ce champ ;
  - à la mention « en travaux » que le cabinet voit en ouvrant le domaine
    sur la clé.

### En travaux : les impayés et leur relance

- Domaine `nh`, en lecture :
  - `GET /nh/debiteurs` rend `PartnerNhDebiteursList` : les payeurs qui
    doivent de l'argent, regroupés par payeur et non par patient (un parent
    pour deux enfants ne fait qu'une ligne). Chaque payeur vient avec ses
    coordonnées, ses patients, son reste dû, son plus ancien retard, sa
    dernière relance, et `payment_url`, le portail où il peut régler en ligne
    quand le cabinet le lui permet ;
  - `GET /nh/echeances` et `GET /nh/echeances/{uuid}` rendent les échéances
    (`PartnerNhEcheance`) ;
  - `GET /nh/reglements` rend les règlements reçus sur 7 jours au plus
    (`PartnerNhReglementsList`).
- N'est dû que ce qui est en retard. Une échéance à venir n'est pas une
  dette, et ce que le cabinet a choisi de ne plus relancer n'est jamais
  rendu.
- Domaine `nh-write`, distinct : `POST /nh/debiteurs/{payer}/relances` et
  `POST /nh/echeances/{uuid}/relances` (`PartnerNhRelanceAdd`) inscrivent au
  dossier une relance que vous avez faite. `.../stop`
  (`PartnerNhRelanceStop`) stoppe la relance. Les deux rendent
  `PartnerNhRelanceDone`.

## 0.5.0

- **Le praticien d'un patient et d'un rendez-vous.** `PartnerPatient`,
  `PatientRdv` et `PatientRdvToTake` gagnent `praticien_name`, l'identifiant
  du praticien. Il vaut `None` quand il n'y en a pas.
- **L'email et le téléphone du patient.** `PartnerPatient` gagne `email` et
  `phone`. Faute de valeur sur le dossier, c'est celle de l'hébergeur ou d'un
  proche : pour un enfant, souvent celle d'un parent.
- **Les rendez-vous et les actes d'une période.** `GET /rdvs/listing` rend
  `PartnerRdvsList`, `GET /actes/listing` rend `PartnerActesList` : des
  identifiants et des valeurs brutes, sur 7 jours au plus (`d1`, `d2`
  inclus). Les actes sont ceux de la vue « Facturé Période » du logiciel.
  Chaque liste a son domaine, `rdvs` et `actes`, que le cabinet ouvre sur la
  clé.
- **La base patient, et ses mises à jour.** `GET /patients/listing` rend
  `PartnerPatientsListing`, une page des patients au dossier ouvert, modifiés
  dans une fenêtre `[mtime_from, mtime_to]`. Sans `mtime_from`, c'est
  l'import complet. On pagine avec `after` et en renvoyant le `mtime_to`
  reçu. La synchronisation suivante part du `mtime_to` de la précédente. Un
  dossier archivé ou supprimé n'est jamais rendu. Domaine `patients-listing`.
- **La liste des praticiens.** `GET /praticiens/listing` rend
  `PartnerPraticiensList` : les praticiens et collaborateurs actifs du
  cabinet, avec leur `name`, celui que portent les rendez-vous. C'est elle qui
  traduit un `praticien_name` en nom affichable.
- **Ce que la clé ouvre.** `GET /key/view` rend `PartnerKeyView` : chaque
  domaine avec `open`, chaque statistique avec `shared`, et le quota par
  minute. Toute clé valide y accède, quels que soient ses domaines : c'est
  l'appel à faire devant un 403 ou un 404 inattendu.
- **La version du contrat.** `GET /version` rend `PartnerVersion`, sans clé :
  la version de ce paquet que l'instance applique. La documentation
  `/api/v1/docs` l'affiche aussi.
- **Le CHANGELOG est publié par l'API**, sur `/api/v1/changelog`, sans clé.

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
