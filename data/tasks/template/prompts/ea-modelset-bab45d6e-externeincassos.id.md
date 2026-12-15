Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 2 hubungan.
Judul: ExterneIncassos

Elemen:
E1. DataObject "INC: ExterneIncassos"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "ExterneIncasso" (di dalam E1)
E6. DataObject "Debiteur" (di dalam E1)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. Label "Overeenkomsten" (di dalam E2)
E10. Label "Vastgoed" (di dalam E2)
E11. Label "Dossier" (di dalam E2)
E12. Label "Onderhoud" (di dalam E2)
E13. Label "Woonruimteverdeling" (di dalam E2)
E14. DataObject "ExterneIncassoActie" (di dalam E1)
E15. Label "Energie" (di dalam E2)
E16. Label "Kwaliteit" (di dalam E2)
E17. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E14 "externeincassoacties"
R2. Association dengan isDirected=true dari E5 ke E6 "debiteur"
