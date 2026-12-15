Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 5 hubungan.
Judul: Clusters

Elemen:
E1. DataObject "VHE: Clusters"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Relatie" (di dalam E1)
E6. DataObject "Cluster" (di dalam E1)
E7. DataObject "Geometrie" (di dalam E1)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. Label "Vastgoed" (di dalam E2)
E12. Label "Dossier" (di dalam E2)
E13. DataObject "Relatierol" (di dalam E1)
E14. DataObject "Eenheid" (di dalam E1)
E15. DataObject "Punt" (di dalam E1)
E16. Label "Onderhoud" (di dalam E2)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. Label "Energie" (di dalam E2)
E19. Label "Kwaliteit" (di dalam E2)
E20. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E6 ke E7 "geometrie"
R2. Association dengan isDirected=true dari E6 ke E14 "eenheden"
R3. Association dengan isDirected=true dari E6 ke E5 "relaties"
R4. Specialization dari E15 ke E7
R5. Association dengan isDirected=true dari E5 ke E13 "rollen"
