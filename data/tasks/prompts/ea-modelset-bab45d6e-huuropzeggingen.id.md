Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 10 hubungan.
Judul: Huuropzeggingen

Elemen:
E1. DataObject "VHE: Huuropzeggingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Huuropzegging" (di dalam E1)
E5. DataObject "Relatie" (di dalam E1)
E6. DataObject "Relatierol" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. Label "Vastgoed" (di dalam E2)
E12. DataObject "RelatieAdres" (di dalam E1)
E13. Label "Dossier" (di dalam E2)
E14. Label "Onderhoud" (di dalam E2)
E15. Label "Woonruimteverdeling" (di dalam E2)
E16. Label "Energie" (di dalam E2)
E17. DataObject "Adres" (di dalam E1)
E18. DataObject "Afspraak" (di dalam E1)
E19. Label "Kwaliteit" (di dalam E2)
E20. Label "Algemeen" (di dalam E2)
E21. DataObject "Eenheidadres" (di dalam E1)
E22. DataObject "Woonplaats" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E18 "inspectieafspraken"
R2. Association dengan isDirected=true dari E4 ke E12 "nieuweAdressen"
R3. Association dengan isDirected=true dari E4 ke E5 "relaties"
R4. Association dengan isDirected=true dari E18 ke E17 "adres"
R5. Association dengan isDirected=true dari E18 ke E5 "relaties"
R6. Association dengan isDirected=true dari E5 ke E12 "adressen"
R7. Association dengan isDirected=true dari E5 ke E6 "rollen"
R8. Association dengan isDirected=true dari E12 ke E17 "adres"
R9. Specialization dari E21 ke E17
R10. Association dengan isDirected=true dari E21 ke E22 "woonplaats"
