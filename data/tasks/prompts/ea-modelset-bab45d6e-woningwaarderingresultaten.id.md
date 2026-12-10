Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 4 hubungan.
Judul: WoningwaarderingResultaten

Elemen:
E1. DataObject "BVG: WoningwaarderingResultaten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "WoningwaarderingResultaat" (di dalam E1)
E5. Label "Financiën" (di dalam E2)
E6. Label "Projectontwikkeling" (di dalam E2)
E7. Label "Relaties" (di dalam E2)
E8. Label "Overeenkomsten" (di dalam E2)
E9. Label "Vastgoed" (di dalam E2)
E10. DataObject "WoningwaarderingCriteriumGroep" (di dalam E1)
E11. DataObject "WoningwaarderingGroep" (di dalam E1)
E12. Label "Dossier" (di dalam E2)
E13. Label "Onderhoud" (di dalam E2)
E14. Label "Woonruimteverdeling" (di dalam E2)
E15. Label "Energie" (di dalam E2)
E16. Label "Kwaliteit" (di dalam E2)
E17. Label "Algemeen" (di dalam E2)
E18. DataObject "WoningwaarderingCriterium" (di dalam E1)
E19. DataObject "Woningwaardering" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E19 ke E18 "criterium"
R2. Association dengan isDirected=true dari E11 ke E19 "woningwaarderingen"
R3. Association dengan isDirected=true dari E11 ke E10 "criteriumGroep"
R4. Association dengan isDirected=true dari E4 ke E11 "groepen"
