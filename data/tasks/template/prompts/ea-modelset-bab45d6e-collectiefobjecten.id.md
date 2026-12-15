Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 5 hubungan.
Judul: CollectiefObjecten

Elemen:
E1. DataObject "OHD: CollectiefObjecten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Adres" (di dalam E1)
E6. DataObject "CollectiefObject" (di dalam E1)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. Label "Overeenkomsten" (di dalam E2)
E10. Label "Vastgoed" (di dalam E2)
E11. DataObject "Eenheidadres" (di dalam E1)
E12. DataObject "Cluster" (di dalam E1)
E13. DataObject "Eenheid" (di dalam E1)
E14. Label "Dossier" (di dalam E2)
E15. Label "Onderhoud" (di dalam E2)
E16. Label "Woonruimteverdeling" (di dalam E2)
E17. Label "Energie" (di dalam E2)
E18. DataObject "Woonplaats" (di dalam E1)
E19. Label "Kwaliteit" (di dalam E2)
E20. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E6 ke E12 "clusters"
R2. Association dengan isDirected=true dari E6 ke E13 "eenheden"
R3. Association dengan isDirected=true dari E6 ke E5 "adres"
R4. Specialization dari E11 ke E5
R5. Association dengan isDirected=true dari E11 ke E18 "woonplaats"
