Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 5 hubungan.
Judul: Puntenberekeningen

Elemen:
E1. DataObject "WRV: Puntenberekeningen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Puntenberekening" (di dalam E1)
E5. DataObject "Overeenkomst" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. Label "Overeenkomsten" (di dalam E2)
E10. DataObject "Puntenmutatie" (di dalam E1)
E11. DataObject "Inschrijving" (di dalam E1)
E12. Label "Vastgoed" (di dalam E2)
E13. Label "Dossier" (di dalam E2)
E14. Label "Onderhoud" (di dalam E2)
E15. Label "Woonruimteverdeling" (di dalam E2)
E16. DataObject "Puntengebeurtenis" (di dalam E1)
E17. DataObject "Adres" (di dalam E1)
E18. Label "Energie" (di dalam E2)
E19. Label "Kwaliteit" (di dalam E2)
E20. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E5 "Inschrijving"
R2. Association dengan isDirected=true dari E4 ke E10 "puntenmutaties"
R3. Association dengan isDirected=true dari E10 ke E16 "gebeurtenissen"
R4. Association dengan isDirected=true dari E16 ke E17 "adres"
R5. Specialization dari E11 ke E5
