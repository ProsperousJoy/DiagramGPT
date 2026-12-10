Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 36 elemen dan 32 hubungan.
Judul: Ondersteuning van referentiecomponenten door technologiecomponenten

Elemen:
E1. Constraint "StUF HR"
E2. Constraint "StUF Kadastrale mutatieservices"
E3. Constraint "Notificaties API-standaard (aanbieden, routeren, abonneren)"
E4. Constraint "Notificaties API-standaard (ontvangen)"
E5. Constraint "Digilevering koppelvlak"
E6. Constraint "Digikoppeling ebMS"
E7. Constraint "Digikoppeling Grote Berichten"
E8. Constraint "BAG Extract"
E9. Constraint "StUF WOZ"
E10. Constraint "BRK Levering"
E11. Constraint "Digikoppeling adapter intern"
E12. Constraint "Digikoppeling WUS"
E13. Constraint "GBA koppelvlak"
E14. Constraint "BAG Compact"
E15. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E16. ApplicationInterface "Notificaties API (ontvangen)"
E17. Constraint "RSGB bevragingen"
E18. Constraint "RSGB"
E19. Constraint "StUF Geo IMGeo"
E20. Constraint "IMKAD Kadastrale percelen"
E21. ApplicationComponent "Notificatierouteringcomponent"
E22. ApplicationComponent "Gemeentelijke servicebuscomponent"
E23. ApplicationComponent "Gegevensdistributiecomponent"
E24. ApplicationComponent "Gegevensmagazijncomponent"
E25. Constraint "StUF BG"
E26. TechnologyService "Platformservices"
E27. TechnologyService "Integratieservices" (di dalam E26)
E28. TechnologyService "Berichtuitwisseling" (di dalam E27)
E29. SystemSoftware "Event broker" (di dalam E28)
E30. SystemSoftware "Message queue" (di dalam E28)
E31. SystemSoftware "Message broker" (di dalam E28)
E32. TechnologyService "Dataservices" (di dalam E26)
E33. TechnologyService "Kopie dataopslag" (di dalam E32)
E34. ApplicationComponent "Data-warehousecomponent" (di dalam E26)
E35. SystemSoftware "Datawarehouse" (di dalam E33)
E36. SystemSoftware "Operational datastore" (di dalam E33)

Hubungan:
R1. Realization dari E24 ke E2 "Aanbevolen"
R2. Realization dari E24 ke E20 "Aanbevolen"
R3. Realization dari E24 ke E18 "Aanbevolen"
R4. Realization dari E24 ke E17 "Aanbevolen"
R5. Realization dari E24 ke E25 "Verplicht"
R6. Realization dari E24 ke E10 "Aanbevolen"
R7. Realization dari E24 ke E14 "Aanbevolen"
R8. Realization dari E24 ke E19 "Verplicht"
R9. Realization dari E24 ke E1 "Aanbevolen"
R10. Realization dari E24 ke E9 "Aanbevolen"
R11. Realization dari E24 ke E8 "Aanbevolen"
R12. Realization dari E23 ke E14 "Aanbevolen"
R13. Realization dari E23 ke E1 "Aanbevolen"
R14. Realization dari E23 ke E19 "Aanbevolen"
R15. Realization dari E23 ke E17 "Aanbevolen"
R16. Realization dari E23 ke E25 "Aanbevolen"
R17. Realization dari E23 ke E13 "Aanbevolen"
R18. Realization dari E23 ke E8 "Aanbevolen"
R19. Composition dari E21 ke E16 "Verplicht"
R20. Composition dari E21 ke E15 "Verplicht"
R21. Realization dari E22 ke E6 "Verplicht"
R22. Realization dari E22 ke E5 "Verplicht"
R23. Realization dari E22 ke E7 "Verplicht"
R24. Realization dari E22 ke E12 "Verplicht"
R25. Realization dari E22 ke E11 "Verplicht"
R26. Serving dari E33 ke E24 "Bedient"
R27. Serving dari E28 ke E21 "Bedient"
R28. Serving dari E28 ke E22 "Bedient"
R29. Serving dari E28 ke E23 "Bedient"
R30. Association dengan isDirected=true dari E34 ke E35 "was-wordt"
R31. Realization dari E15 ke E3
R32. Realization dari E16 ke E4
