Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 11 hubungan.
Judul: Overeenkomsten

Elemen:
E1. DataObject "BOG: Overeenkomsten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Prijscomponent" (di dalam E1)
E6. DataObject "Overeenkomst" (di dalam E1)
E7. DataObject "Betaalwijze" (di dalam E1)
E8. DataObject "Betaalgegeven" (di dalam E1)
E9. Label "Projectontwikkeling" (di dalam E2)
E10. Label "Relaties" (di dalam E2)
E11. Label "Overeenkomsten" (di dalam E2)
E12. DataObject "Incassomachtiging" (di dalam E1)
E13. Label "Vastgoed" (di dalam E2)
E14. Label "Dossier" (di dalam E2)
E15. Label "Onderhoud" (di dalam E2)
E16. Label "Woonruimteverdeling" (di dalam E2)
E17. Label "Energie" (di dalam E2)
E18. DataObject "Relatie" (di dalam E1)
E19. Label "Kwaliteit" (di dalam E2)
E20. Label "Algemeen" (di dalam E2)
E21. DataObject "Huurovereenkomst" (di dalam E1)
E22. DataObject "Serviceovereenkomst" (di dalam E1)
E23. DataObject "Onderhoudsovereenkomst" (di dalam E1)
E24. DataObject "Koopovereenkomst" (di dalam E1)
E25. DataObject "Inschrijving" (di dalam E1)
E26. DataObject "Relatierol" (di dalam E1)

Hubungan:
R1. Specialization dari E21 ke E6
R2. Association dengan isDirected=true dari E6 ke E5 "prijscomponenten"
R3. Association dengan isDirected=true dari E6 ke E18 "relaties"
R4. Association dengan isDirected=true dari E6 ke E7 "betaalwijzen"
R5. Specialization dari E22 ke E6
R6. Specialization dari E23 ke E6
R7. Specialization dari E24 ke E6
R8. Association dengan isDirected=true dari E18 ke E26 "rollen"
R9. Association dengan isDirected=true dari E7 ke E8 "betaalgegeven"
R10. Association dengan isDirected=true dari E7 ke E12 "incassomachtiging"
R11. Specialization dari E25 ke E6
