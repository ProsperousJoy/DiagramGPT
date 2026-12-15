Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 17 hubungan.
Judul: Eenheden

Elemen:
E1. DataObject "WRV: Eenheden"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Eenheid" (di dalam E1)
E5. DataObject "Adres" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. DataObject "Cluster" (di dalam E1)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. DataObject "Eenheidadres" (di dalam E1)
E12. DataObject "Woonplaats" (di dalam E1)
E13. DataObject "Eenheidcriterium" (di dalam E1)
E14. Label "Vastgoed" (di dalam E2)
E15. DataObject "Relatie" (di dalam E1)
E16. Label "Dossier" (di dalam E2)
E17. Label "Onderhoud" (di dalam E2)
E18. DataObject "Buurt" (di dalam E1)
E19. DataObject "Energieprestatie" (di dalam E1)
E20. Label "Woonruimteverdeling" (di dalam E2)
E21. Label "Energie" (di dalam E2)
E22. DataObject "Relatierol" (di dalam E1)
E23. Label "Kwaliteit" (di dalam E2)
E24. DataObject "Wijk" (di dalam E1)
E25. DataObject "Renovatie" (di dalam E1)
E26. Label "Algemeen" (di dalam E2)
E27. DataObject "Prijscomponent" (di dalam E1)
E28. DataObject "Gemeente" (di dalam E1)
E29. DataObject "Ruimte" (di dalam E1)
E30. DataObject "Geometrie" (di dalam E1)
E31. DataObject "Pand" (di dalam E1)
E32. DataObject "Punt" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E7 "clusters"
R2. Association dengan isDirected=true dari E4 ke E13 "criteria"
R3. Association dengan isDirected=true dari E4 ke E5 "adres"
R4. Association dengan isDirected=true dari E4 ke E19 "energieprestaties"
R5. Association dengan isDirected=true dari E4 ke E25 "renovatie"
R6. Association dengan isDirected=true dari E4 ke E15 "relaties"
R7. Association dengan isDirected=true dari E4 ke E31 "panden"
R8. Association dengan isDirected=true dari E4 ke E27 "prijscomponenten"
R9. Association dengan isDirected=true dari E4 ke E29 "ruimten"
R10. Specialization dari E32 ke E30
R11. Association dengan isDirected=true dari E15 ke E22 "rollen"
R12. Specialization dari E11 ke E5
R13. Association dengan isDirected=true dari E11 ke E12 "woonplaats"
R14. Association dengan isDirected=true dari E11 ke E18 "buurt"
R15. Association dengan isDirected=true dari E11 ke E24 "wijk"
R16. Association dengan isDirected=true dari E11 ke E28 "gemeente"
R17. Association dengan isDirected=true dari E11 ke E30 "geometrie"
