Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 19 hubungan.
Judul: Relaties

Elemen:
E1. DataObject "BRG: Relaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Contactgegeven" (di dalam E1)
E5. DataObject "Relatie" (di dalam E1)
E6. DataObject "Relatiegroep" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. DataObject "Rechtspersoon" (di dalam E1)
E11. Label "Overeenkomsten" (di dalam E2)
E12. Label "Vastgoed" (di dalam E2)
E13. Label "Dossier" (di dalam E2)
E14. DataObject "RelatieAdres" (di dalam E1)
E15. DataObject "Relatierol" (di dalam E1)
E16. Label "Onderhoud" (di dalam E2)
E17. DataObject "NatuurlijkPersoon" (di dalam E1)
E18. Label "Woonruimteverdeling" (di dalam E2)
E19. Label "Energie" (di dalam E2)
E20. Label "Kwaliteit" (di dalam E2)
E21. DataObject "Adres" (di dalam E1)
E22. DataObject "Woonplaats" (di dalam E1)
E23. Label "Algemeen" (di dalam E2)
E24. DataObject "Opleiding" (di dalam E1)
E25. DataObject "Account" (di dalam E1)
E26. DataObject "BuitenlandsAdres" (di dalam E1)
E27. DataObject "Eenheidadres" (di dalam E1)
E28. DataObject "Postadres" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E17 ke E24 "opleidingen"
R2. Association dengan isDirected=true dari E17 ke E25 "Account"
R3. Specialization dari E17 ke E5
R4. Association dengan isDirected=true dari E5 ke E14 "adressen"
R5. Association dengan isDirected=true dari E5 ke E6 "groepen"
R6. Association dengan isDirected=true dari E5 ke E4 "contactgegevens"
R7. Association dengan isDirected=true dari E5 ke E15 "rollen"
R8. Association dengan isDirected=true dari E14 ke E21 "adres"
R9. Specialization dari E6 ke E5
R10. Association dengan isDirected=true dari E6 ke E5 "relaties"
R11. Association dengan isDirected=true dari E15 ke E4 "contactgegevens"
R12. Association dengan isDirected=true dari E15 ke E14 "relatieadressen"
R13. Specialization dari E10 ke E5
R14. Association dengan isDirected=true dari E10 ke E5 "relaties"
R15. Specialization dari E26 ke E21
R16. Association dengan isDirected=true dari E28 ke E22 "woonplaats"
R17. Specialization dari E28 ke E21
R18. Specialization dari E27 ke E21
R19. Association dengan isDirected=true dari E27 ke E22 "woonplaats"
