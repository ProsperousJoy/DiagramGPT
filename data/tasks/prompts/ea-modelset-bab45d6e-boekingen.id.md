Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 6 hubungan.
Judul: Boekingen

Elemen:
E1. DataObject "BFG: Boekingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Betaalgegeven" (di dalam E1)
E5. DataObject "Boeking" (di dalam E1)
E6. DataObject "Debiteur" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. Label "Vastgoed" (di dalam E2)
E12. DataObject "Aflettering" (di dalam E1)
E13. DataObject "IncassoOpdracht" (di dalam E1)
E14. DataObject "Boekingdetail" (di dalam E1)
E15. Label "Dossier" (di dalam E2)
E16. Label "Onderhoud" (di dalam E2)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. Label "Energie" (di dalam E2)
E19. DataObject "BtwTarief" (di dalam E1)
E20. Label "Kwaliteit" (di dalam E2)
E21. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E6 "debiteur"
R2. Association dengan isDirected=true dari E5 ke E12 "afletteringen"
R3. Association dengan isDirected=true dari E5 ke E14 "boekingdetails"
R4. Association dengan isDirected=true dari E5 ke E13 "incassoOpdracht"
R5. Association dengan isDirected=true dari E5 ke E4 "betaalgegeven"
R6. Association dengan isDirected=true dari E14 ke E19 "btwTarief"
