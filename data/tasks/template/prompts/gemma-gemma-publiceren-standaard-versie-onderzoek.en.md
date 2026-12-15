Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 4 relationships.
Title: Publiceren Standaard(versie) onderzoek

Elements:
E1. Grouping "In onderzoek"
E2. Constraint "RNI koppelvlak bijhouding" (inside E1)
E3. Constraint "RNI koppelvlak bijhouding LO RNI 2.11" (inside E2)
E4. Constraint "Koppelvlak berichtenbox voor ondernemers" (inside E1)
E5. Grouping "StUF familie"
E6. Grouping "Buitengemeentelijke ketenstandaarden"
E7. Grouping "Informatiemodel"
E8. Constraint "imORI"
E9. Constraint "Open Raadsinformatie API-standaard"
E10. Grouping "StUF-standaarden"
E11. Constraint "StUF Participatieladder" (inside E10)
E12. Grouping "Binnengemeentelijke standaarden"
E13. Constraint "BAG-WOZ testset" (inside E12)
E14. Grouping "Informatiemodellen"
E15. Constraint "Popolo" (inside E14)
E16. Constraint "Popolo alpha" (inside E15)

Relationships:
R1. Aggregation from E5 to E11
R2. Aggregation from E6 to E11
R3. Aggregation from E1 to E11
R4. Aggregation from E7 to E15
