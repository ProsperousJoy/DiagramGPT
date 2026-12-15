Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 33 elemen dan 22 hubungan.
Judul: Relaties

Elemen:
E1. DataObject "WRV: Relaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Contactgegeven" (di dalam E1)
E5. DataObject "Relatie" (di dalam E1)
E6. DataObject "Relatiegroep" (di dalam E1)
E7. DataObject "Regeling" (di dalam E1)
E8. Label "Financiën" (di dalam E2)
E9. Label "Projectontwikkeling" (di dalam E2)
E10. Label "Relaties" (di dalam E2)
E11. DataObject "Rechtspersoon" (di dalam E1)
E12. DataObject "Voorrangsregeling" (di dalam E1)
E13. Label "Overeenkomsten" (di dalam E2)
E14. Label "Vastgoed" (di dalam E2)
E15. Label "Dossier" (di dalam E2)
E16. DataObject "RelatieAdres" (di dalam E1)
E17. DataObject "Relatierol" (di dalam E1)
E18. DataObject "NatuurlijkPersoon" (di dalam E1)
E19. DataObject "VoorrangsregelingProfiel" (di dalam E1)
E20. Label "Onderhoud" (di dalam E2)
E21. Label "Woonruimteverdeling" (di dalam E2)
E22. Label "Energie" (di dalam E2)
E23. DataObject "Adres" (di dalam E1)
E24. DataObject "Woonplaats" (di dalam E1)
E25. Label "Kwaliteit" (di dalam E2)
E26. Label "Algemeen" (di dalam E2)
E27. DataObject "Opleiding" (di dalam E1)
E28. DataObject "Account" (di dalam E1)
E29. DataObject "Inkomen" (di dalam E1)
E30. DataObject "Woonsituatie" (di dalam E1)
E31. DataObject "BuitenlandsAdres" (di dalam E1)
E32. DataObject "Eenheidadres" (di dalam E1)
E33. DataObject "Postadres" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E17 "rollen"
R2. Association dengan isDirected=true dari E5 ke E4 "contactgegevens"
R3. Association dengan isDirected=true dari E5 ke E16 "adressen"
R4. Specialization dari E6 ke E5
R5. Association dengan isDirected=true dari E6 ke E5 "relaties"
R6. Specialization dari E11 ke E5
R7. Association dengan isDirected=true dari E17 ke E16 "relatieadressen"
R8. Association dengan isDirected=true dari E17 ke E4 "contactgegevens"
R9. Association dengan isDirected=true dari E16 ke E23 "adres"
R10. Association dengan isDirected=true dari E18 ke E29 "inkomens"
R11. Association dengan isDirected=true dari E18 ke E28 "Account"
R12. Association dengan isDirected=true dari E18 ke E27 "opleidingen"
R13. Specialization dari E18 ke E5
R14. Association dengan isDirected=true dari E18 ke E7 "regelingen"
R15. Association dengan isDirected=true dari E18 ke E12 "voorrangsregelingen"
R16. Association dengan isDirected=true dari E18 ke E30 "woonsituatie"
R17. Specialization dari E33 ke E23
R18. Association dengan isDirected=true dari E33 ke E24 "woonplaats"
R19. Association dengan isDirected=true dari E32 ke E24 "woonplaats"
R20. Specialization dari E32 ke E23
R21. Specialization dari E31 ke E23
R22. Association dengan isDirected=true dari E12 ke E19 "profiel"
