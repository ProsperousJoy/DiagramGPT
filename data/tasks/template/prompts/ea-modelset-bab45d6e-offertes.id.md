Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 8 hubungan.
Judul: Offertes

Elemen:
E1. DataObject "OHD: Offertes"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Relatie" (di dalam E1)
E5. DataObject "Offerte" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. DataObject "Prijsaanpassing" (di dalam E1)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. DataObject "Relatierol" (di dalam E1)
E12. DataObject "Offerteregel" (di dalam E1)
E13. Label "Vastgoed" (di dalam E2)
E14. Label "Dossier" (di dalam E2)
E15. Label "Onderhoud" (di dalam E2)
E16. Label "Woonruimteverdeling" (di dalam E2)
E17. DataObject "BtwTarief" (di dalam E1)
E18. Label "Energie" (di dalam E2)
E19. Label "Kwaliteit" (di dalam E2)
E20. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E12 "regels"
R2. Association dengan isDirected=true dari E5 ke E4 "relaties"
R3. Association dengan isDirected=true dari E5 ke E8 "korting"
R4. Association dengan isDirected=true dari E5 ke E8 "toeslag"
R5. Association dengan isDirected=true dari E4 ke E11 "rollen"
R6. Association dengan isDirected=true dari E12 ke E8 "toeslag"
R7. Association dengan isDirected=true dari E12 ke E8 "korting"
R8. Association dengan isDirected=true dari E12 ke E17 "btwTarief"
