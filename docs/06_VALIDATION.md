# Validation
Le test local vérifie la couverture exacte des 365 mois-jours, l'unicité des identifiants, l'absence de dates civiles et de champs de date dans le temporal, la présence des trois cycles pour les dossiers dominicaux et les références de source. Le check de l'Authoring Kit contrôle la cohérence locale. Aucun test ne vaut validation individuelle des repères, ni qualification indépendante, ni approbation ecclésiastique. Publication et activation sont hors périmètre.

Le test `tests/validate_collection.py` contrôle l’équilibre, l’unicité, les références, la couverture, les paires et l’indépendance calendaire des liens mobiles.

`tests/validate_context.py` contrôle la couverture, les références, les valeurs de ratings, l’alternance horaire, les options impaires, l’absence d’affectation civile mobile et les cas sensibles explicites. Aucun contrôle technique ne remplace la révision éditoriale des ratings.
