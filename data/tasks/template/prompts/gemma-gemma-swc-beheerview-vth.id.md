Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 15 hubungan.
Judul: SWC beheerview VTH

Elemen:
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
E14. ApplicationService "Ondersteunen van vergunningverlening" (di dalam E13)
E15. ApplicationService "Ondersteunen van toezicht" (di dalam E13)
E16. ApplicationService "Ondersteunen van handhaving" (di dalam E13)
E17. ApplicationInterface "Omgevingsdocumenten Presenteren API"
E18. Constraint "Omgevingsdocument presenteren API-standaard"

Hubungan:
R1. Composition dari E13 ke E8 "Verplicht"
R2. Realization dari E8 ke E1
R3. Realization dari E8 ke E2 "Verplicht"
R4. Realization dari E9 ke E2 "Verplicht"
R5. Realization dari E9 ke E3
R6. Serving dari E9 ke E13 "Verplicht"
R7. Serving dari E10 ke E13 "Verplicht"
R8. Realization dari E10 ke E4
R9. Realization dari E11 ke E5 "Aanbevolen"
R10. Serving dari E11 ke E13 "Verplicht"
R11. Realization dari E12 ke E7 "Aanbevolen"
R12. Realization dari E12 ke E6
R13. Serving dari E12 ke E13 "Aanbevolen"
R14. Realization dari E17 ke E18
R15. Serving dari E17 ke E13 "Aanbevolen"
