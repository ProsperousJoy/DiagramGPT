Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 13 relationships.
Title: Duurzaam opslaan en ontsluiten informatieobjecten view

Elements:
E1. BusinessFunction "In bewaring nemen van informatieobjecten"
E2. BusinessFunction "Duurzaam bewaren en beheren van informatieobjecten"
E3. BusinessFunction "Ontsluiten van informatieobjecten"
E4. ApplicationService "Duurzaam opslaan en ontsluiten informatieobjecten"
E5. ApplicationComponent "Archiefregistratiecomponent"
E6. ApplicationService "Valideren van informatieobjecten"
E7. ApplicationService "Opslaan en ontsluiten data informatieobjecten"
E8. Constraint "CMIS"
E9. Constraint "TMLO"
E10. ApplicationService "Converteren informatieobject naar duurzaam formaat"
E11. ApplicationService "Opslaan en ontsluiten metagegevens informatieobjecten"
E12. ApplicationService "Verwijderen/vernietigen van informatieobjecten"
E13. Constraint "PDF/A"
E14. Constraint "ODF"

Relationships:
R1. Serving from E4 to E3
R2. Serving from E4 to E2
R3. Serving from E4 to E1
R4. Aggregation from E4 to E11
R5. Aggregation from E4 to E12
R6. Aggregation from E4 to E6
R7. Aggregation from E4 to E10
R8. Aggregation from E4 to E7
R9. Realization from E5 to E14 "Aanbevolen"
R10. Realization from E5 to E8 "Verplicht"
R11. Realization from E5 to E9 "Verplicht"
R12. Realization from E5 to E13 "Verplicht"
R13. Realization from E5 to E4
