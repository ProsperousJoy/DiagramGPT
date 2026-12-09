Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 8 hubungan.
Judul: Reclamaties

Elemen:
E1. DataObject "WRV: Reclamaties"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Puntengebeurtenis" (di dalam E1)
E5. DataObject "Reclamatie" (di dalam E1)
E6. DataObject "Relatierol" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. DataObject "Contactmoment" (di dalam E1)
E12. DataObject "Relatie" (di dalam E1)
E13. DataObject "Contactgegeven" (di dalam E1)
E14. Label "Vastgoed" (di dalam E2)
E15. Label "Dossier" (di dalam E2)
E16. Label "Onderhoud" (di dalam E2)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. DataObject "NatuurlijkPersoon" (di dalam E1)
E19. DataObject "Telefoonnummer" (di dalam E1)
E20. Label "Energie" (di dalam E2)
E21. Label "Kwaliteit" (di dalam E2)
E22. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E4 "gebeurtenis"
R2. Association dengan isDirected=true dari E5 ke E12 "relatie"
R3. Association dengan isDirected=true dari E5 ke E11 "contactmomenten"
R4. Association dengan isDirected=true dari E12 ke E13 "contactgegevens"
R5. Association dengan isDirected=true dari E12 ke E6 "rollen"
R6. Specialization dari E19 ke E13
R7. Association dengan isDirected=true dari E11 ke E12 "relaties"
R8. Specialization dari E18 ke E12
