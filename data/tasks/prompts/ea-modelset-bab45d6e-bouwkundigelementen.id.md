Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 8 hubungan.
Judul: BouwkundigElementen

Elemen:
E1. DataObject "OHD: BouwkundigElementen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Bouwdeel" (di dalam E1)
E5. DataObject "BouwkundigElement" (di dalam E1)
E6. DataObject "Garantie" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. Label "Vastgoed" (di dalam E2)
E12. Label "Dossier" (di dalam E2)
E13. DataObject "Relatie" (di dalam E1)
E14. DataObject "Relatierol" (di dalam E1)
E15. Label "Onderhoud" (di dalam E2)
E16. Label "Woonruimteverdeling" (di dalam E2)
E17. Label "Energie" (di dalam E2)
E18. Label "Kwaliteit" (di dalam E2)
E19. DataObject "Rechtspersoon" (di dalam E1)
E20. DataObject "Onderhoudsleverancier" (di dalam E1)
E21. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E6 "garanties"
R2. Association dengan isDirected=true dari E5 ke E13 "relaties"
R3. Association dengan isDirected=true dari E5 ke E4 "bouwdeel"
R4. Association dengan isDirected=true dari E6 ke E13 "relatie"
R5. Specialization dari E19 ke E13
R6. Association dengan isDirected=true dari E19 ke E13 "relaties"
R7. Association dengan isDirected=true dari E13 ke E14 "rollen"
R8. Specialization dari E20 ke E19
