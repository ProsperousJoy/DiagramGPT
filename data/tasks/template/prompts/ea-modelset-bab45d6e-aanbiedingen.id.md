Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 5 hubungan.
Judul: Aanbiedingen

Elemen:
E1. DataObject "WRV: Aanbiedingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Aanbieding" (di dalam E1)
E6. Label "Projectontwikkeling" (di dalam E2)
E7. Label "Relaties" (di dalam E2)
E8. Label "Overeenkomsten" (di dalam E2)
E9. Label "Vastgoed" (di dalam E2)
E10. DataObject "Contactmoment" (di dalam E1)
E11. Label "Dossier" (di dalam E2)
E12. Label "Onderhoud" (di dalam E2)
E13. Label "Woonruimteverdeling" (di dalam E2)
E14. Label "Energie" (di dalam E2)
E15. Label "Kwaliteit" (di dalam E2)
E16. DataObject "Contactgegeven" (di dalam E1)
E17. DataObject "Relatie" (di dalam E1)
E18. DataObject "Relatierol" (di dalam E1)
E19. Label "Algemeen" (di dalam E2)
E20. DataObject "NatuurlijkPersoon" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E10 "contactmomenten"
R2. Association dengan isDirected=true dari E17 ke E18 "rollen"
R3. Association dengan isDirected=true dari E17 ke E16 "contactgegevens"
R4. Association dengan isDirected=true dari E10 ke E17 "relaties"
R5. Specialization dari E20 ke E17
