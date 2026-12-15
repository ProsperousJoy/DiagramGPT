Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 15 relationships.
Title: SWC beheerview VTH

Elements:
E1. Constraint "Verzoeknotificatie ontvangen ebMS-standaard"
E2. Constraint "STAM - Aanvragen en meldingen"
E3. Constraint "Verzoek afhandelen API-standaard"
E4. Constraint "Samenwerkfunctionaliteit API-standaard"
E5. Constraint "Catalogus opvragen API-standaard"
E6. Constraint "3PAS API-standaard"
E7. Constraint "TPOD BOPA"
E8. ApplicationInterface "Verzoeknotificatie ontvangen ebMS"
E9. ApplicationInterface "Verzoek afhandelen API"
E10. ApplicationInterface "Samenwerkfunctionaliteit API"
E11. ApplicationInterface "Catalogus opvragen API"
E12. ApplicationInterface "3PAS API"
E13. ApplicationComponent "Vergunning- Toezicht- en Handhavingcomponent fysieke leefomgeving"
E14. ApplicationService "Ondersteunen van vergunningverlening" (inside E13)
E15. ApplicationService "Ondersteunen van toezicht" (inside E13)
E16. ApplicationService "Ondersteunen van handhaving" (inside E13)
E17. ApplicationInterface "Omgevingsdocumenten Presenteren API"
E18. Constraint "Omgevingsdocument presenteren API-standaard"

Relationships:
R1. Composition from E13 to E8 "Verplicht"
R2. Realization from E8 to E1
R3. Realization from E8 to E2 "Verplicht"
R4. Realization from E9 to E2 "Verplicht"
R5. Realization from E9 to E3
R6. Serving from E9 to E13 "Verplicht"
R7. Serving from E10 to E13 "Verplicht"
R8. Realization from E10 to E4
R9. Realization from E11 to E5 "Aanbevolen"
R10. Serving from E11 to E13 "Verplicht"
R11. Realization from E12 to E7 "Aanbevolen"
R12. Realization from E12 to E6
R13. Serving from E12 to E13 "Aanbevolen"
R14. Realization from E17 to E18
R15. Serving from E17 to E13 "Aanbevolen"
