Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 35 elemen dan 26 hubungan.
Judul: Kandidaten

Elemen:
E1. DataObject "WRV: Kandidaten"
E2. Grouping "Legenda informatiedomeinen"
E3. DataObject "Kandidaat" (di dalam E1)
E4. Label "Organisatie" (di dalam E2)
E5. DataObject "Contactgegeven" (di dalam E1)
E6. DataObject "Postadres" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. DataObject "Relatierol" (di dalam E1)
E11. DataObject "Relatie" (di dalam E1)
E12. DataObject "RelatieAdres" (di dalam E1)
E13. DataObject "Adres" (di dalam E1)
E14. DataObject "Eenheidadres" (di dalam E1)
E15. DataObject "Woonplaats" (di dalam E1)
E16. Label "Overeenkomsten" (di dalam E2)
E17. Label "Vastgoed" (di dalam E2)
E18. Label "Dossier" (di dalam E2)
E19. DataObject "BuitenlandsAdres" (di dalam E1)
E20. Label "Onderhoud" (di dalam E2)
E21. DataObject "Overeenkomst" (di dalam E1)
E22. DataObject "Relatiegroep" (di dalam E1)
E23. DataObject "NatuurlijkPersoon" (di dalam E1)
E24. Label "Woonruimteverdeling" (di dalam E2)
E25. Label "Energie" (di dalam E2)
E26. Label "Kwaliteit" (di dalam E2)
E27. Label "Algemeen" (di dalam E2)
E28. DataObject "Inschrijving" (di dalam E1)
E29. DataObject "Inkomen" (di dalam E1)
E30. DataObject "Opleiding" (di dalam E1)
E31. DataObject "Woonsituatie" (di dalam E1)
E32. DataObject "Signalering" (di dalam E1)
E33. DataObject "Voorrangsregeling" (di dalam E1)
E34. DataObject "VoorrangsregelingProfiel" (di dalam E1)
E35. DataObject "AuthentiekGegeven" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E23 ke E32 "signaleringen"
R2. Association dengan isDirected=true dari E23 ke E30 "opleidingen"
R3. Association dengan isDirected=true dari E23 ke E29 "inkomens"
R4. Specialization dari E23 ke E11
R5. Association dengan isDirected=true dari E23 ke E31 "woonsituatie"
R6. Association dengan isDirected=true dari E23 ke E33 "voorrangsregelingen"
R7. Association dengan isDirected=true dari E3 ke E11 "relatie"
R8. Association dengan isDirected=true dari E30 ke E35 "authentiekGegeven"
R9. Association dengan isDirected=true dari E29 ke E35 "authentiekGegeven"
R10. Association dengan isDirected=true dari E11 ke E5 "contactgegevens"
R11. Association dengan isDirected=true dari E11 ke E10 "rollen"
R12. Association dengan isDirected=true dari E11 ke E21 "overeenkomsten"
R13. Association dengan isDirected=true dari E11 ke E12 "adressen"
R14. Association dari E11 ke E35 "authentiekGegeven"
R15. Specialization dari E22 ke E11
R16. Association dengan isDirected=true dari E22 ke E11 "relaties"
R17. Association dengan isDirected=true dari E12 ke E13 "adres"
R18. Association dengan isDirected=true dari E6 ke E15 "woonplaats"
R19. Specialization dari E6 ke E13
R20. Association dengan isDirected=true dari E14 ke E15 "woonplaats"
R21. Specialization dari E14 ke E13
R22. Specialization dari E19 ke E13
R23. Association dengan isDirected=true dari E31 ke E35 "authentiekGegeven"
R24. Specialization dari E28 ke E21
R25. Association dengan isDirected=true dari E33 ke E34 "profiel"
R26. Association dengan isDirected=true dari E33 ke E35 "authentiekgegeven"
