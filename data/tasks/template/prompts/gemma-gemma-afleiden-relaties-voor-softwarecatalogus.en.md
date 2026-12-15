Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 30 relationships.
Title: Afleiden relaties voor Softwarecatalogus

Elements:
E1. Label "Af te leiden relaties voor de Softwarecatalgous"
E2. Label "standaardversies voor referentiecomponenten"
E3. ApplicationComponent "Zaakregistratiecomponent"
E4. Label "In de GEMMA worden de verplichte / aanbevolen relaties gedefinieerd op de standaard. Voor de Softwarecatalogus zijn de verplicht / aanbevolen relaties gedefinieerd op de standaardversie (reden hiervoor is historie, zo was het gedefinieerd in de GEMMA 1)"
E5. Label "Afleiden voor RC aanbieder"
E6. ApplicationInterface "Zaken API"
E7. Constraint "Zaken API-standaard v1.x"
E8. Constraint "Zaken API-standaard"
E9. Label "Afleiden voor RC afnemer"
E10. ApplicationComponent "Zaakafhandelcomponent"
E11. Label "standaarden voor landelijke voorzieningen"
E12. ApplicationComponent "LV-BAG - Basisregistratie Adressen en Gebouwen"
E13. Label "Blijven afleiden voor door LV aangeboden applicatie-services (deze modellering is oud)"
E14. ApplicationService "Raadplegen BAG"
E15. ApplicationService "Bijhouding BAG"
E16. Label "Afleiden relatie naar API-standaard voor door LV aangeboden API"
E17. Grouping "Informatiemodel"
E18. Grouping "Eindproduct"
E19. Constraint "BAG Grondslagen Catalogus" (inside E17)
E20. Constraint "BAG LV koppelvlak" (inside E18)
E21. Constraint "BAG bevragen API-standaard" (inside E18)
E22. ApplicationInterface "BAG bevragen API"
E23. Constraint "BAG bevragen API-standaard (actueel)" (inside E18)
E24. Label "Afleiden voor RC afnemer. Let op: relatie op standaardversie ipv standaard."
E25. ApplicationComponent "BAG-beheercomponent"
E26. ApplicationComponent "Inkomenscomponent"
E27. ApplicationComponent "WRO-component"

Relationships:
R1. Realization from E12 to E14
R2. Realization from E12 to E15
R3. Composition from E12 to E22
R4. Realization from E14 to E19
R5. Realization from E15 to E19
R6. Realization from E15 to E20
R7. Realization from E22 to E21
R8. Serving from E22 to E26 "Aanbevolen"
R9. Serving from E22 to E27 "Aanbevolen"
R10. Line from E26 to E24
R11. Specialization from E23 to E21
R12. Realization from E25 to E20 "Verplicht"
R13. Realization from E25 to E19 "Verplicht"
R14. Line from E16 to E12
R15. Line from E16 to E21
R16. Line from E13 to E12
R17. Line from E13 to E20
R18. Line from E24 to E23
R19. Realization from E10 to E8 "Verplicht"
R20. Line from R19 to E4
R21. Serving from E6 to E10 "Verplicht"
R22. Realization from E6 to E8
R23. Realization from E3 to E8 "Verplicht"
R24. Composition from E3 to E6 "Verplicht"
R25. Line from E3 to E5
R26. Line from E9 to E10
R27. Line from E5 to E7
R28. Line from E4 to R23
R29. Specialization from E7 to E8
R30. Line from E7 to E9
