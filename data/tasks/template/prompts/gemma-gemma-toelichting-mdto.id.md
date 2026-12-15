Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 16 hubungan.
Judul: Toelichting MDTO

Elemen:
E1. Grouping "Informatiemodel"
E2. Constraint "MDTO Metagegevensschema" (di dalam E1)
E3. Constraint "MDTO Metagegevensschema (actueel)" (di dalam E2)
E4. ApplicationComponent "Documentbeheercomponent"
E5. ApplicationComponent "Archiefregistratiecomponent"
E6. Grouping "Eindproduct"
E7. Constraint "MDTO RDF-ontologie" (di dalam E6)
E8. Constraint "MDTO RDF-ontologie 1.0" (di dalam E7)
E9. ApplicationComponent "Documentregistratiecomponent"
E10. ApplicationComponent "Archiefbeheercomponent"
E11. Constraint "MDTO XML-schema" (di dalam E6)
E12. Constraint "MDTO XML-schema 1.0" (di dalam E11)
E13. Constraint "MDTO-specificatie SIP" (di dalam E6)
E14. Constraint "MDTO-specificatie SIP (actueel)" (di dalam E13)

Hubungan:
R1. Realization dari E4 ke E13 "Aanbevolen"
R2. Realization dari E4 ke E11 "Aanbevolen"
R3. Realization dari E4 ke E7 "Aanbevolen"
R4. Realization dari E4 ke E2 "Aanbevolen"
R5. Realization dari E9 ke E13 "Aanbevolen"
R6. Realization dari E9 ke E11 "Aanbevolen"
R7. Realization dari E9 ke E7 "Aanbevolen"
R8. Realization dari E9 ke E2 "Aanbevolen"
R9. Realization dari E10 ke E13 "Aanbevolen"
R10. Realization dari E10 ke E11 "Aanbevolen"
R11. Realization dari E10 ke E7 "Aanbevolen"
R12. Realization dari E10 ke E2 "Verplicht"
R13. Realization dari E5 ke E13 "Aanbevolen"
R14. Realization dari E5 ke E11 "Aanbevolen"
R15. Realization dari E5 ke E7 "Aanbevolen"
R16. Realization dari E5 ke E2 "Verplicht"
