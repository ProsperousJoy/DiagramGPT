Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 36 elements and 32 relationships.
Title: Ondersteuning van referentiecomponenten door technologiecomponenten

Elements:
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
E27. TechnologyService "Integratieservices" (inside E26)
E28. TechnologyService "Berichtuitwisseling" (inside E27)
E29. SystemSoftware "Event broker" (inside E28)
E30. SystemSoftware "Message queue" (inside E28)
E31. SystemSoftware "Message broker" (inside E28)
E32. TechnologyService "Dataservices" (inside E26)
E33. TechnologyService "Kopie dataopslag" (inside E32)
E34. ApplicationComponent "Data-warehousecomponent" (inside E26)
E35. SystemSoftware "Datawarehouse" (inside E33)
E36. SystemSoftware "Operational datastore" (inside E33)

Relationships:
R1. Realization from E24 to E2 "Aanbevolen"
R2. Realization from E24 to E20 "Aanbevolen"
R3. Realization from E24 to E18 "Aanbevolen"
R4. Realization from E24 to E17 "Aanbevolen"
R5. Realization from E24 to E25 "Verplicht"
R6. Realization from E24 to E10 "Aanbevolen"
R7. Realization from E24 to E14 "Aanbevolen"
R8. Realization from E24 to E19 "Verplicht"
R9. Realization from E24 to E1 "Aanbevolen"
R10. Realization from E24 to E9 "Aanbevolen"
R11. Realization from E24 to E8 "Aanbevolen"
R12. Realization from E23 to E14 "Aanbevolen"
R13. Realization from E23 to E1 "Aanbevolen"
R14. Realization from E23 to E19 "Aanbevolen"
R15. Realization from E23 to E17 "Aanbevolen"
R16. Realization from E23 to E25 "Aanbevolen"
R17. Realization from E23 to E13 "Aanbevolen"
R18. Realization from E23 to E8 "Aanbevolen"
R19. Composition from E21 to E16 "Verplicht"
R20. Composition from E21 to E15 "Verplicht"
R21. Realization from E22 to E6 "Verplicht"
R22. Realization from E22 to E5 "Verplicht"
R23. Realization from E22 to E7 "Verplicht"
R24. Realization from E22 to E12 "Verplicht"
R25. Realization from E22 to E11 "Verplicht"
R26. Serving from E33 to E24 "Bedient"
R27. Serving from E28 to E21 "Bedient"
R28. Serving from E28 to E22 "Bedient"
R29. Serving from E28 to E23 "Bedient"
R30. Association with isDirected=true from E34 to E35 "was-wordt"
R31. Realization from E15 to E3
R32. Realization from E16 to E4
