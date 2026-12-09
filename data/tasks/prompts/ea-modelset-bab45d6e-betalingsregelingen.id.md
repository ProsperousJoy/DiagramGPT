Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 5 hubungan.
Judul: Betalingsregelingen

Elemen:
E1. DataObject "INC: Betalingsregelingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Betalingsregeling" (di dalam E1)
E5. DataObject "Betaalwijze" (di dalam E1)
E6. DataObject "Betaalgegeven" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. Label "Vastgoed" (di dalam E2)
E12. DataObject "Boeking" (di dalam E1)
E13. DataObject "BetalingsregelingTermijn" (di dalam E1)
E14. DataObject "Incassomachtiging" (di dalam E1)
E15. Label "Dossier" (di dalam E2)
E16. Label "Onderhoud" (di dalam E2)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. Label "Energie" (di dalam E2)
E19. Label "Kwaliteit" (di dalam E2)
E20. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E13 "termijnen"
R2. Association dengan isDirected=true dari E4 ke E12 "boekingen"
R3. Association dengan isDirected=true dari E4 ke E5 "betaalwijze"
R4. Association dengan isDirected=true dari E5 ke E6 "betaalgegeven"
R5. Association dengan isDirected=true dari E5 ke E14 "incassomachtiging"
