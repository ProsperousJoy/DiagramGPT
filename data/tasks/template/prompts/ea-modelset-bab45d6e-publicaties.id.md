Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 35 elemen dan 22 hubungan.
Judul: Publicaties

Elemen:
E1. DataObject "WRV: Publicaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Publicatie" (di dalam E1)
E6. DataObject "HuidigeGebruiker" (di dalam E1)
E7. DataObject "Contactgegeven" (di dalam E1)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. DataObject "Eenheid" (di dalam E1)
E12. DataObject "Cluster" (di dalam E1)
E13. Label "Vastgoed" (di dalam E2)
E14. Label "Dossier" (di dalam E2)
E15. Label "Onderhoud" (di dalam E2)
E16. DataObject "Adres" (di dalam E1)
E17. DataObject "Eenheidadres" (di dalam E1)
E18. DataObject "Woonplaats" (di dalam E1)
E19. Label "Woonruimteverdeling" (di dalam E2)
E20. Label "Energie" (di dalam E2)
E21. Label "Kwaliteit" (di dalam E2)
E22. DataObject "Eenheidcriterium" (di dalam E1)
E23. DataObject "Buurt" (di dalam E1)
E24. Label "Algemeen" (di dalam E2)
E25. DataObject "Relatie" (di dalam E1)
E26. DataObject "Energieprestatie" (di dalam E1)
E27. DataObject "Wijk" (di dalam E1)
E28. DataObject "NatuurlijkPersoon" (di dalam E1)
E29. DataObject "Renovatie" (di dalam E1)
E30. DataObject "Gemeente" (di dalam E1)
E31. DataObject "Prijscomponent" (di dalam E1)
E32. DataObject "Ruimte" (di dalam E1)
E33. DataObject "Geometrie" (di dalam E1)
E34. DataObject "Pand" (di dalam E1)
E35. DataObject "Punt" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E6 "huidigeGebruiker"
R2. Association dengan isDirected=true dari E5 ke E11 "eenheden"
R3. Association dengan isDirected=true dari E5 ke E12 "clusters"
R4. Specialization dari E28 ke E25
R5. Specialization dari E17 ke E16
R6. Association dengan isDirected=true dari E17 ke E18 "woonplaats"
R7. Association dengan isDirected=true dari E17 ke E23 "buurt"
R8. Association dengan isDirected=true dari E17 ke E27 "wijk"
R9. Association dengan isDirected=true dari E17 ke E30 "gemeente"
R10. Association dengan isDirected=true dari E17 ke E33 "geometrie"
R11. Association dengan isDirected=true dari E6 ke E7 "contactgegevens"
R12. Association dengan isDirected=true dari E6 ke E25 "relatie"
R13. Association dengan isDirected=true dari E11 ke E34 "panden"
R14. Association dengan isDirected=true dari E11 ke E25 "relaties"
R15. Association dengan isDirected=true dari E11 ke E16 "adres"
R16. Association dengan isDirected=true dari E11 ke E22 "criteria"
R17. Association dengan isDirected=true dari E11 ke E26 "energieprestaties"
R18. Association dengan isDirected=true dari E11 ke E29 "renovatie"
R19. Association dengan isDirected=true dari E11 ke E12 "clusters"
R20. Association dengan isDirected=true dari E11 ke E31 "prijscomponenten"
R21. Association dengan isDirected=true dari E11 ke E32 "ruimten"
R22. Specialization dari E35 ke E33
