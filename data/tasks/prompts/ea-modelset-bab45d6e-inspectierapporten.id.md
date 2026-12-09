Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 5 hubungan.
Judul: Inspectierapporten

Elemen:
E1. DataObject "OHD: Inspectierapporten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Inspectierapport" (di dalam E1)
E6. DataObject "Relatie" (di dalam E1)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. Label "Overeenkomsten" (di dalam E2)
E10. DataObject "Relatierol" (di dalam E1)
E11. Label "Vastgoed" (di dalam E2)
E12. Label "Dossier" (di dalam E2)
E13. DataObject "Defect" (di dalam E1)
E14. DataObject "Onderhoudstaak" (di dalam E1)
E15. Label "Onderhoud" (di dalam E2)
E16. Label "Woonruimteverdeling" (di dalam E2)
E17. Label "Energie" (di dalam E2)
E18. Label "Kwaliteit" (di dalam E2)
E19. Label "Algemeen" (di dalam E2)
E20. DataObject "BouwkundigElement" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E13 "geconstateerdeDefecten"
R2. Association dengan isDirected=true dari E5 ke E6 "relaties"
R3. Association dengan isDirected=true dari E5 ke E14 "voorgesteldeOnderhoudstaken"
R4. Association dengan isDirected=true dari E6 ke E10 "rollen"
R5. Association dengan isDirected=true dari E13 ke E20 "bouwkundigElement"
