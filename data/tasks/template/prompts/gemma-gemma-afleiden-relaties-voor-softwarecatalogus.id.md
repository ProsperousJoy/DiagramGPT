Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 30 hubungan.
Judul: Afleiden relaties voor Softwarecatalogus

Elemen:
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
E19. Constraint "BAG Grondslagen Catalogus" (di dalam E17)
E20. Constraint "BAG LV koppelvlak" (di dalam E18)
E21. Constraint "BAG bevragen API-standaard" (di dalam E18)
E22. ApplicationInterface "BAG bevragen API"
E23. Constraint "BAG bevragen API-standaard (actueel)" (di dalam E18)
E24. Label "Afleiden voor RC afnemer. Let op: relatie op standaardversie ipv standaard."
E25. ApplicationComponent "BAG-beheercomponent"
E26. ApplicationComponent "Inkomenscomponent"
E27. ApplicationComponent "WRO-component"

Hubungan:
R1. Realization dari E12 ke E14
R2. Realization dari E12 ke E15
R3. Composition dari E12 ke E22
R4. Realization dari E14 ke E19
R5. Realization dari E15 ke E19
R6. Realization dari E15 ke E20
R7. Realization dari E22 ke E21
R8. Serving dari E22 ke E26 "Aanbevolen"
R9. Serving dari E22 ke E27 "Aanbevolen"
R10. Line dari E26 ke E24
R11. Specialization dari E23 ke E21
R12. Realization dari E25 ke E20 "Verplicht"
R13. Realization dari E25 ke E19 "Verplicht"
R14. Line dari E16 ke E12
R15. Line dari E16 ke E21
R16. Line dari E13 ke E12
R17. Line dari E13 ke E20
R18. Line dari E24 ke E23
R19. Realization dari E10 ke E8 "Verplicht"
R20. Line dari R19 ke E4
R21. Serving dari E6 ke E10 "Verplicht"
R22. Realization dari E6 ke E8
R23. Realization dari E3 ke E8 "Verplicht"
R24. Composition dari E3 ke E6 "Verplicht"
R25. Line dari E3 ke E5
R26. Line dari E9 ke E10
R27. Line dari E5 ke E7
R28. Line dari E4 ke R23
R29. Specialization dari E7 ke E8
R30. Line dari E7 ke E9
