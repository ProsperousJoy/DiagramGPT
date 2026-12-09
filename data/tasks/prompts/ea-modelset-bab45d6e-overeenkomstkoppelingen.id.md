Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 8 hubungan.
Judul: Overeenkomstkoppelingen

Elemen:
E1. DataObject "WRV: Overeenkomstkoppelingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Overeenkomstkoppeling" (di dalam E1)
E5. DataObject "Account" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. Label "Overeenkomsten" (di dalam E2)
E10. DataObject "Overeenkomst" (di dalam E1)
E11. DataObject "Relatie" (di dalam E1)
E12. DataObject "NatuurlijkPersoon" (di dalam E1)
E13. Label "Vastgoed" (di dalam E2)
E14. Label "Dossier" (di dalam E2)
E15. Label "Onderhoud" (di dalam E2)
E16. Label "Woonruimteverdeling" (di dalam E2)
E17. Label "Energie" (di dalam E2)
E18. DataObject "Inschrijving" (di dalam E1)
E19. DataObject "RelatieAdres" (di dalam E1)
E20. DataObject "Relatierol" (di dalam E1)
E21. Label "Kwaliteit" (di dalam E2)
E22. Label "Algemeen" (di dalam E2)
E23. DataObject "Adres" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E10 ke E11 "relaties"
R2. Association dengan isDirected=true dari E11 ke E19 "adressen"
R3. Association dengan isDirected=true dari E11 ke E20 "rollen"
R4. Specialization dari E12 ke E11
R5. Association dengan isDirected=true dari E12 ke E5 "Account"
R6. Association dengan isDirected=true dari E19 ke E23 "adres"
R7. Association dengan isDirected=true dari E4 ke E10 "overeenkomsten"
R8. Specialization dari E18 ke E10
