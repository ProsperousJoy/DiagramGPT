Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 9 hubungan.
Judul: Inkoopfacturen

Elemen:
E1. DataObject "OHD: Inkoopfacturen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Betaalgegeven" (di dalam E1)
E5. DataObject "Inkoopfactuur" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. DataObject "Factuur" (di dalam E1)
E10. DataObject "Prijsaanpassing" (di dalam E1)
E11. Label "Overeenkomsten" (di dalam E2)
E12. Label "Vastgoed" (di dalam E2)
E13. Label "Dossier" (di dalam E2)
E14. DataObject "Woonplaats" (di dalam E1)
E15. Label "Onderhoud" (di dalam E2)
E16. DataObject "Factuurregel" (di dalam E1)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. Label "Energie" (di dalam E2)
E19. Label "Kwaliteit" (di dalam E2)
E20. Label "Algemeen" (di dalam E2)
E21. DataObject "BtwTarief" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E14 "rekeningPlaats"
R2. Association dengan isDirected=true dari E5 ke E4 "betaalgegevens"
R3. Specialization dari E5 ke E9
R4. Association dengan isDirected=true dari E9 ke E10 "toeslag"
R5. Association dengan isDirected=true dari E9 ke E10 "korting"
R6. Association dengan isDirected=true dari E9 ke E16 "regels"
R7. Association dengan isDirected=true dari E16 ke E21 "BtwTarief"
R8. Association dengan isDirected=true dari E16 ke E10 "korting"
R9. Association dengan isDirected=true dari E16 ke E10 "toeslag"
