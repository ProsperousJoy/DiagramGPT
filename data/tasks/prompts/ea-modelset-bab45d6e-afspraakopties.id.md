Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 8 hubungan.
Judul: AfspraakOpties

Elemen:
E1. DataObject "OHD: AfspraakOpties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "AfspraakOptie" (di dalam E1)
E5. DataObject "Relatie" (di dalam E1)
E6. DataObject "Relatierol" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. DataObject "Adres" (di dalam E1)
E12. DataObject "NatuurlijkPersoon" (di dalam E1)
E13. Label "Vastgoed" (di dalam E2)
E14. Label "Dossier" (di dalam E2)
E15. Label "Onderhoud" (di dalam E2)
E16. Label "Woonruimteverdeling" (di dalam E2)
E17. DataObject "Eenheidadres" (di dalam E1)
E18. DataObject "Geometrie" (di dalam E1)
E19. Label "Energie" (di dalam E2)
E20. Label "Kwaliteit" (di dalam E2)
E21. Label "Algemeen" (di dalam E2)
E22. DataObject "Woonplaats" (di dalam E1)
E23. DataObject "Punt" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E11 "adres"
R2. Association dengan isDirected=true dari E4 ke E5 "relaties"
R3. Specialization dari E12 ke E5
R4. Specialization dari E23 ke E18
R5. Association dengan isDirected=true dari E5 ke E6 "rollen"
R6. Specialization dari E17 ke E11
R7. Association dengan isDirected=true dari E17 ke E22 "woonplaats"
R8. Association dengan isDirected=true dari E17 ke E18 "geometrie"
