Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 7 hubungan.
Judul: Dossiers

Elemen:
E1. DataObject "BDO: Dossiers"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Dossier" (di dalam E1)
E5. DataObject "Zaak" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. Label "Overeenkomsten" (di dalam E2)
E10. Label "Vastgoed" (di dalam E2)
E11. DataObject "Relatie" (di dalam E1)
E12. DataObject "Relatierol" (di dalam E1)
E13. Label "Dossier" (di dalam E2)
E14. Label "Onderhoud" (di dalam E2)
E15. Label "Woonruimteverdeling" (di dalam E2)
E16. Label "Energie" (di dalam E2)
E17. Label "Kwaliteit" (di dalam E2)
E18. DataObject "NatuurlijkPersoon" (di dalam E1)
E19. DataObject "Rechtspersoon" (di dalam E1)
E20. DataObject "Relatiegroep" (di dalam E1)
E21. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E5 "zaken"
R2. Association dengan isDirected=true dari E4 ke E11 "relaties"
R3. Association dengan isDirected=true dari E11 ke E12 "rollen"
R4. Specialization dari E18 ke E11
R5. Specialization dari E19 ke E11
R6. Specialization dari E20 ke E11
R7. Association dengan isDirected=true dari E20 ke E11 "relaties"
