Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 7 hubungan.
Judul: Onderzoeksopdrachten

Elemen:
E1. DataObject "KMT: Onderzoeksopdrachten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Onderzoeksopdracht" (di dalam E1)
E5. Label "Financiën" (di dalam E2)
E6. Label "Projectontwikkeling" (di dalam E2)
E7. Label "Relaties" (di dalam E2)
E8. DataObject "Adres" (di dalam E1)
E9. Label "Overeenkomsten" (di dalam E2)
E10. Label "Vastgoed" (di dalam E2)
E11. Label "Dossier" (di dalam E2)
E12. DataObject "Relatie" (di dalam E1)
E13. DataObject "Contactgegeven" (di dalam E1)
E14. DataObject "Postadres" (di dalam E1)
E15. DataObject "Vragenlijst" (di dalam E1)
E16. Label "Onderhoud" (di dalam E2)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. Label "Energie" (di dalam E2)
E19. Label "Kwaliteit" (di dalam E2)
E20. DataObject "Woonplaats" (di dalam E1)
E21. DataObject "VragenlijstRegel" (di dalam E1)
E22. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E12 "relatie"
R2. Association dengan isDirected=true dari E4 ke E13 "contactgegeven"
R3. Association dengan isDirected=true dari E4 ke E15 "vragenlijst"
R4. Association dengan isDirected=true dari E4 ke E8 "postadres"
R5. Association dengan isDirected=true dari E15 ke E21 "vragen"
R6. Association dengan isDirected=true dari E14 ke E20 "woonplaats"
R7. Specialization dari E14 ke E8
