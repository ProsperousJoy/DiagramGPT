Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 21 hubungan.
Judul: LV02 Publiceren overheidsinformatie view

Elemen:
E1. BusinessService "Geconsolideerde teksten digitaal ter beschikking te stellen"
E2. BusinessService "De wegwijzer naar informatie en diensten van alle overheden"
E3. ApplicationComponent "DROP - Decentrale Regelgeving en Officiële Publicaties"
E4. ApplicationComponent "Overheid.nl"
E5. ApplicationComponent "GVOP - Gemeenschappelijke voorziening Officiële Publicaties" (di dalam E3)
E6. ApplicationService "Invoeren decentrale regelgeving"
E7. ApplicationService "Publiceren decentrale regelgeving"
E8. ApplicationService "Registreren overheids producten en diensten"
E9. ApplicationComponent "Samenwerkende Catalogi verwijsregister"
E10. ApplicationService "Publiceren overheids producten en diensten"
E11. Constraint "OWMS"
E12. Constraint "IPMV"
E13. Constraint "Samenwerkende Catalogi"
E14. ApplicationComponent "Open-data-portaalcomponent"
E15. ApplicationComponent "Vergunning- Toezicht- Handhavingcomponent"
E16. ApplicationComponent "Producten-en-dienstencataloguscomponent"
E17. Constraint "Samenwerkende Catalogi 4.0"
E18. ApplicationComponent "Mijngemeentecomponent"
E19. ApplicationComponent "Webcontentpublicatie- en beheercomponent"

Hubungan:
R1. Realization dari E6 ke E11
R2. Realization dari E4 ke E2
R3. Serving dari E7 ke E4
R4. Realization dari E7 ke E11
R5. Realization dari E18 ke E11 "Verplicht"
R6. Realization dari E18 ke E12 "Aanbevolen"
R7. Realization dari E14 ke E11 "Aanbevolen"
R8. Realization dari E14 ke E12 "Aanbevolen"
R9. Realization dari E19 ke E11 "Verplicht"
R10. Realization dari E15 ke E12 "Aanbevolen"
R11. Realization dari E3 ke E6
R12. Flow dari E3 ke E4
R13. Realization dari E3 ke E7
R14. Realization dari E3 ke E1
R15. Realization dari E8 ke E13
R16. Realization dari E9 ke E8
R17. Flow dari E9 ke E4
R18. Realization dari E9 ke E10
R19. Realization dari E16 ke E13 "Verplicht"
R20. Serving dari E10 ke E4
R21. Specialization dari E17 ke E13
