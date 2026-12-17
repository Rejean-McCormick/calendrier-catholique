# AI Context — Couche thématique du calendrier catholique

This is a deterministic, derived orientation document for offline AI reading. It is not the canon.

- State ref: `urn:kristal:state:calendrier-catholique`
- State Logical Commitment: `sha256:403a42aa560a1e4605dc4ffdab8d859bca18097f9c7335eb92362a9ddd6a50a2`
- Workspace profile: `open`
- Native model: `layered_temporal_thematic_catalog`
- Canonical artifacts: `10`
- Sources: `6`
- External pinned references: `0`
- Materialization manifests: `0`
- Workspace-local materialization blobs: `0`

## Reading rule

Treat `canon/` and the exact `state/state-snapshot.json` as the semantic basis. Treat `ai/` as derived navigation. Use `sources/` for provenance. Materialization manifests describe physical representations and may point to local or external bytes without changing semantic identity. Do not require GitHub or any executable tool to read this package.

---

## Included orientation from `docs/00_INTENT_AND_SCOPE.md`

# Intention et périmètre
Créer une couche thématique détachable du corpus catholique centralisé : jours fixes, temporal non daté, questions transversales, et raccordement futur aux passages. Les activités sont complémentaires à la messe, dans un cadre sacré. Périmètre initial francophone, rite romain, repères canadiens et universels non exhaustifs.

---

## Included orientation from `docs/01_SEMANTIC_BOUNDARY.md`

# Frontière sémantique
Ce Kristal possède ses repères, thèmes et propositions de rapprochements. Il ne possède ni le texte des œuvres, ni les identifiants canoniques des auteurs et passages, ni le calendrier d’occurrences effectives, ni la doctrine. Le corpus cible n'est pas fourni sous une identité d'état et un engagement logique connus ; aucune dépendance externe épinglée n'est donc inventée. L'état local est déclaré dans kristal.workspace.json.

---

## Included orientation from `docs/02_NATIVE_MODEL.md`

# Modèle natif et contrats logiques
Modèle à axes indépendants : sanctoral éditorial récurrent (365 enregistrements MM-JJ), temporal par célébration et cycle (A/B/C ou ABC), thèmes et rapprochements. Identifiants locaux stables. Le temporal ne contient ni dates civiles ni affectation aux jours fixes. La relation thème-passage est plusieurs-à-plusieurs, résolue par le corpus externe. Les quatre contrats propres au domaine sont `calendrier-catholique.jours-fixes`, `.temporal-mobile`, `.rapprochements`, `.statut-editorial`, version 1.0.0 ; leurs charges utiles sont les JSON natifs enregistrés dans l'index v9. La forme native préserve les variantes et les régimes de savoir ; aucune conversion arbitraire en graphe KQ/KP v11 n'est effectuée.

Extension : deux contrats additionnels `calendrier-catholique.collection-themes` et `calendrier-catholique.liens-themes`, version 1.0.0. Les thèmes COL- sont indépendants du calendrier ; les liens pointent vers les identifiants existants TH- ou Q-, et non vers des occurrences civiles. Chaque famille comporte une paire pratique/abstraite.

Extension contexte : quatre contrats additionnels `.charte-contexte`, `.referentiel-ratings`, `.evenements-contextualises`, `.programmation-horaire` v1.0.0. Chaque plage référence un modèle d’événement porteur d’un rating multidimensionnel ; les options aux heures impaires sont des remplacements. La charte est commune et non configurable par rating. Les 679 gabarits (674 ancrages préexistants et 5 dossiers sensibles) ne sont pas des occurrences ; aucun jour civil n’est ajouté au temporal.

---

## Included orientation from `docs/03_EPISTEMIC_MODEL.md`

# Modèle épistémique
Les thèmes, questions, et l'assemblage sont des propositions éditoriales générées avec assistance IA. Les repères de la version initiale sont à valider ; les références ajoutées s'appuient notamment sur la table canadienne historique de 1992, qui ne remplace pas le lectionnaire actuel. L'autorité ecclésiastique et les responsables du corpus restent responsables de la validation. Une référence n'implique pas que le corpus contienne le passage. Voir canon/epistemic/statut.json.

La collection et les associations sont des propositions éditoriales. Les correspondances lexicales ne prouvent ni pertinence doctrinale ni présence d’un passage dans le corpus ; les associations complémentaires et manuelles sont indiquées explicitement.

Charte et ratings : propositions éditoriales, classifications par libellé et dossiers explicites, non approbation ecclésiastique ni validation individuelle du traitement. Le responsable doit revoir les textes, l’âge, l’intensité et les avertissements avant annonce.

---

## Included orientation from `docs/04_CANONICAL_DERIVED.md`

# Canon et dérivés
Les JSON enregistrés dans canon/domain et canon/epistemic sont les charges natives de ce projet (canon de projet, non canon doctrinal). Le catalogue de sources documente leur provenance. L'index v9 et les engagements logiques sont produits par l'Authoring Kit. Les vues AI et fichiers de découverte sont dérivés ; aucune projection annuelle datée n'est livrée. Les dates d'exécution technique dans des métadonnées éventuelles ne sont pas des dates liturgiques.
