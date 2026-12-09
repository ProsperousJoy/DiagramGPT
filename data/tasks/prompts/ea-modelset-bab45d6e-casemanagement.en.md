Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 9 relationships.
Title: Casemanagement

Elements:
E1. Grouping "Ketenproces Beheren Dossiers"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Klantbedieningsfunctie" (inside E2)
E4. BusinessProcess "BP Bediening Klant" (inside E1)
E5. BusinessProcess "BP Beheren Dossier" (inside E1)
E6. BusinessProcess "BP Beheren Caseload" (inside E1)
E7. BusinessInteraction "Beheren Dossiers"

Relationships:
R1. Triggering from E4 to E6 "Opvragen Zaak"
R2. Triggering from E4 to E5 "Opvragen Dossier"
R3. Triggering from E4 to E5 "Opvragen Informatieobject"
R4. Triggering from E4 to E6 "Doorgeven Zaak"
R5. Triggering from E4 to E5 "Doorgeven Informatieobject"
R6. Triggering from E6 to E4 "Synchroniseren Zaak"
R7. Triggering from E5 to E4 "Synchroniseren Dossier"
R8. Triggering from E5 to E4 "Synchroniseren Informatieobject"
R9. Composition from E7 to E1
