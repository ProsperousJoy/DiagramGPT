Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 13 hubungan.
Judul: Duurzaam opslaan en ontsluiten informatieobjecten view

Elemen:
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

Hubungan:
R1. Serving dari E4 ke E3
R2. Serving dari E4 ke E2
R3. Serving dari E4 ke E1
R4. Aggregation dari E4 ke E11
R5. Aggregation dari E4 ke E12
R6. Aggregation dari E4 ke E6
R7. Aggregation dari E4 ke E10
R8. Aggregation dari E4 ke E7
R9. Realization dari E5 ke E14 "Aanbevolen"
R10. Realization dari E5 ke E8 "Verplicht"
R11. Realization dari E5 ke E9 "Verplicht"
R12. Realization dari E5 ke E13 "Verplicht"
R13. Realization dari E5 ke E4
