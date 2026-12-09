Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 3 hubungan.
Judul: Informatieobjecten

Elemen:
E1. DataObject "BDO: Informatieobjecten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Informatieobject" (di dalam E1)
E5. Label "Financiën" (di dalam E2)
E6. Label "Projectontwikkeling" (di dalam E2)
E7. Label "Relaties" (di dalam E2)
E8. Label "Overeenkomsten" (di dalam E2)
E9. Label "Vastgoed" (di dalam E2)
E10. DataObject "Contactmoment" (di dalam E1)
E11. Label "Dossier" (di dalam E2)
E12. Label "Onderhoud" (di dalam E2)
E13. Label "Woonruimteverdeling" (di dalam E2)
E14. Label "Energie" (di dalam E2)
E15. DataObject "Relatie" (di dalam E1)
E16. DataObject "Relatierol" (di dalam E1)
E17. Label "Kwaliteit" (di dalam E2)
E18. Label "Algemeen" (di dalam E2)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E10 "contactmomenten"
R2. Association dengan isDirected=true dari E10 ke E15 "relaties"
R3. Association dengan isDirected=true dari E15 ke E16 "rollen"
