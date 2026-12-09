Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 4 hubungan.
Judul: Sancties

Elemen:
E1. DataObject "WRV: Sancties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Sanctie" (di dalam E1)
E6. DataObject "Overeenkomst" (di dalam E1)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. Label "Overeenkomsten" (di dalam E2)
E10. Label "Vastgoed" (di dalam E2)
E11. DataObject "Puntengebeurtenis" (di dalam E1)
E12. DataObject "Inschrijving" (di dalam E1)
E13. Label "Dossier" (di dalam E2)
E14. Label "Onderhoud" (di dalam E2)
E15. Label "Woonruimteverdeling" (di dalam E2)
E16. Label "Energie" (di dalam E2)
E17. DataObject "Adres" (di dalam E1)
E18. Label "Kwaliteit" (di dalam E2)
E19. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E11 "gebeurtenissen"
R2. Association dengan isDirected=true dari E5 ke E6 "inschrijving"
R3. Association dengan isDirected=true dari E11 ke E17 "adres"
R4. Specialization dari E12 ke E6
