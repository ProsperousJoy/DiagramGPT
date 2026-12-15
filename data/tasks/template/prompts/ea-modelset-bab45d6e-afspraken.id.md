Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 11 hubungan.
Judul: Afspraken

Elemen:
E1. DataObject "OHD: Afspraken"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Defect" (di dalam E1)
E5. DataObject "Afspraak" (di dalam E1)
E6. DataObject "Adres" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. DataObject "Contactgegeven" (di dalam E1)
E12. DataObject "Relatie" (di dalam E1)
E13. DataObject "Eenheidadres" (di dalam E1)
E14. DataObject "Geometrie" (di dalam E1)
E15. Label "Vastgoed" (di dalam E2)
E16. Label "Dossier" (di dalam E2)
E17. Label "Onderhoud" (di dalam E2)
E18. Label "Woonruimteverdeling" (di dalam E2)
E19. DataObject "Telefoonnummer" (di dalam E1)
E20. DataObject "NatuurlijkPersoon" (di dalam E1)
E21. DataObject "Woonplaats" (di dalam E1)
E22. DataObject "Punt" (di dalam E1)
E23. Label "Energie" (di dalam E2)
E24. Label "Kwaliteit" (di dalam E2)
E25. Label "Algemeen" (di dalam E2)
E26. DataObject "Relatierol" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E12 "relaties"
R2. Association dengan isDirected=true dari E5 ke E6 "adres"
R3. Association dengan isDirected=true dari E5 ke E4 "defecten"
R4. Association dengan isDirected=true dari E12 ke E11 "contactgegevens"
R5. Association dengan isDirected=true dari E12 ke E26 "rollen"
R6. Specialization dari E22 ke E14
R7. Specialization dari E20 ke E12
R8. Specialization dari E19 ke E11
R9. Specialization dari E13 ke E6
R10. Association dengan isDirected=true dari E13 ke E21 "woonplaats"
R11. Association dengan isDirected=true dari E13 ke E14 "geometrie"
