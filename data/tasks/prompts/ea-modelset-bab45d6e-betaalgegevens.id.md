Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 3 hubungan.
Judul: Betaalgegevens

Elemen:
E1. DataObject "BRG: Betaalgegevens"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Betaalgegeven" (di dalam E1)
E5. DataObject "Woonplaats" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. Label "Overeenkomsten" (di dalam E2)
E10. DataObject "Relatie" (di dalam E1)
E11. Label "Vastgoed" (di dalam E2)
E12. Label "Dossier" (di dalam E2)
E13. Label "Onderhoud" (di dalam E2)
E14. Label "Woonruimteverdeling" (di dalam E2)
E15. DataObject "Relatierol" (di dalam E1)
E16. Label "Energie" (di dalam E2)
E17. Label "Kwaliteit" (di dalam E2)
E18. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E10 ke E15 "rollen"
R2. Association dengan isDirected=true dari E4 ke E10 "relatie"
R3. Association dengan isDirected=true dari E4 ke E5 "rekeningPlaats"
