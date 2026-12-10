Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 15 hubungan.
Judul: Eenheden

Elemen:
E1. DataObject "VHE: Eenheden"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Prijscomponent" (di dalam E1)
E6. DataObject "Eenheid" (di dalam E1)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. DataObject "Eenheidcriterium" (di dalam E1)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. DataObject "Relatie" (di dalam E1)
E12. Label "Vastgoed" (di dalam E2)
E13. DataObject "Energieprestatie" (di dalam E1)
E14. Label "Dossier" (di dalam E2)
E15. Label "Onderhoud" (di dalam E2)
E16. DataObject "Relatierol" (di dalam E1)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. DataObject "Ruimte" (di dalam E1)
E19. Label "Energie" (di dalam E2)
E20. Label "Kwaliteit" (di dalam E2)
E21. Label "Algemeen" (di dalam E2)
E22. DataObject "Pand" (di dalam E1)
E23. DataObject "Adres" (di dalam E1)
E24. DataObject "Cluster" (di dalam E1)
E25. DataObject "Eenheidadres" (di dalam E1)
E26. DataObject "Buurt" (di dalam E1)
E27. DataObject "Wijk" (di dalam E1)
E28. DataObject "Woonplaats" (di dalam E1)
E29. DataObject "Gemeente" (di dalam E1)
E30. DataObject "Stadsdeel" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E6 ke E23 "adres"
R2. Association dengan isDirected=true dari E6 ke E5 "prijscomponenten"
R3. Association dengan isDirected=true dari E6 ke E8 "criteria"
R4. Association dengan isDirected=true dari E6 ke E13 "energieprestaties"
R5. Association dengan isDirected=true dari E6 ke E22 "panden"
R6. Association dengan isDirected=true dari E6 ke E24 "clusters"
R7. Association dengan isDirected=true dari E6 ke E11 "relaties"
R8. Association dengan isDirected=true dari E6 ke E18 "ruimten"
R9. Association dengan isDirected=true dari E27 ke E30 "stadsdeel"
R10. Specialization dari E25 ke E23
R11. Association dengan isDirected=true dari E25 ke E27 "wijk"
R12. Association dengan isDirected=true dari E25 ke E28 "woonplaats"
R13. Association dengan isDirected=true dari E25 ke E26 "buurt"
R14. Association dengan isDirected=true dari E25 ke E29 "gemeente"
R15. Association dengan isDirected=true dari E11 ke E16 "rollen"
