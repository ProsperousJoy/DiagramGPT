Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 12 hubungan.
Judul: Zaken

Elemen:
E1. DataObject "BDO: Zaken"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Zaakrol" (di dalam E1)
E6. DataObject "Zaak" (di dalam E1)
E7. DataObject "Dossier" (di dalam E1)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. DataObject "Zaaktype" (di dalam E1)
E12. Label "Vastgoed" (di dalam E2)
E13. Label "Dossier" (di dalam E2)
E14. Label "Onderhoud" (di dalam E2)
E15. DataObject "Relatierol" (di dalam E1)
E16. DataObject "Relatie" (di dalam E1)
E17. DataObject "Zaakstatus" (di dalam E1)
E18. Label "Woonruimteverdeling" (di dalam E2)
E19. Label "Energie" (di dalam E2)
E20. Label "Kwaliteit" (di dalam E2)
E21. DataObject "Zaakobject" (di dalam E1)
E22. Label "Algemeen" (di dalam E2)
E23. DataObject "Rechtspersoon" (di dalam E1)
E24. DataObject "NatuurlijkPersoon" (di dalam E1)
E25. DataObject "Relatiegroep" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E6 ke E17 "zaakstatussen"
R2. Association dengan isDirected=true dari E6 ke E11 "zaaktype"
R3. Association dengan isDirected=true dari E6 ke E5 "rollen"
R4. Association dengan isDirected=true dari E6 ke E16 "relaties"
R5. Association dengan isDirected=true dari E6 ke E21 "objecten"
R6. Association dengan isDirected=true dari E6 ke E7 "dossier"
R7. Association dengan isDirected=true dari E5 ke E16 "relatie"
R8. Association dengan isDirected=true dari E16 ke E15 "rollen"
R9. Specialization dari E23 ke E16
R10. Specialization dari E24 ke E16
R11. Specialization dari E25 ke E16
R12. Association dengan isDirected=true dari E25 ke E16 "relaties"
