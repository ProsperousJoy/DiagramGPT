Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 16 relationships.
Title: Toelichting MDTO

Elements:
E1. Grouping "Informatiemodel"
E2. Constraint "MDTO Metagegevensschema" (inside E1)
E3. Constraint "MDTO Metagegevensschema (actueel)" (inside E2)
E4. ApplicationComponent "Documentbeheercomponent"
E5. ApplicationComponent "Archiefregistratiecomponent"
E6. Grouping "Eindproduct"
E7. Constraint "MDTO RDF-ontologie" (inside E6)
E8. Constraint "MDTO RDF-ontologie 1.0" (inside E7)
E9. ApplicationComponent "Documentregistratiecomponent"
E10. ApplicationComponent "Archiefbeheercomponent"
E11. Constraint "MDTO XML-schema" (inside E6)
E12. Constraint "MDTO XML-schema 1.0" (inside E11)
E13. Constraint "MDTO-specificatie SIP" (inside E6)
E14. Constraint "MDTO-specificatie SIP (actueel)" (inside E13)

Relationships:
R1. Realization from E4 to E13 "Aanbevolen"
R2. Realization from E4 to E11 "Aanbevolen"
R3. Realization from E4 to E7 "Aanbevolen"
R4. Realization from E4 to E2 "Aanbevolen"
R5. Realization from E9 to E13 "Aanbevolen"
R6. Realization from E9 to E11 "Aanbevolen"
R7. Realization from E9 to E7 "Aanbevolen"
R8. Realization from E9 to E2 "Aanbevolen"
R9. Realization from E10 to E13 "Aanbevolen"
R10. Realization from E10 to E11 "Aanbevolen"
R11. Realization from E10 to E7 "Aanbevolen"
R12. Realization from E10 to E2 "Verplicht"
R13. Realization from E5 to E13 "Aanbevolen"
R14. Realization from E5 to E11 "Aanbevolen"
R15. Realization from E5 to E7 "Aanbevolen"
R16. Realization from E5 to E2 "Verplicht"
