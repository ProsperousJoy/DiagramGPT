Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 12 hubungan.
Judul: Toewijzingen

Elemen:
E1. DataObject "WRV: Toewijzingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Overeenkomst" (di dalam E1)
E5. DataObject "Toewijzing" (di dalam E1)
E6. DataObject "Voorrangsregeling" (di dalam E1)
E7. Label "Financiën" (di dalam E2)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. DataObject "Kandidaat" (di dalam E1)
E11. Label "Overeenkomsten" (di dalam E2)
E12. DataObject "VoorrangsregelingProfiel" (di dalam E1)
E13. Label "Vastgoed" (di dalam E2)
E14. Label "Dossier" (di dalam E2)
E15. Label "Onderhoud" (di dalam E2)
E16. DataObject "Relatierol" (di dalam E1)
E17. DataObject "Relatie" (di dalam E1)
E18. Label "Woonruimteverdeling" (di dalam E2)
E19. Label "Energie" (di dalam E2)
E20. Label "Kwaliteit" (di dalam E2)
E21. Label "Algemeen" (di dalam E2)
E22. DataObject "Relatiegroep" (di dalam E1)
E23. DataObject "NatuurlijkPersoon" (di dalam E1)
E24. DataObject "Inkomen" (di dalam E1)
E25. DataObject "Opleiding" (di dalam E1)
E26. DataObject "Signalering" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E4 "overeenkomst"
R2. Association dengan isDirected=true dari E5 ke E6 "voorrangsregelingen"
R3. Association dengan isDirected=true dari E5 ke E10 "kandidaat"
R4. Association dengan isDirected=true dari E6 ke E12 "profiel"
R5. Association dengan isDirected=true dari E10 ke E17 "relatie"
R6. Association dengan isDirected=true dari E23 ke E24 "inkomens"
R7. Association dengan isDirected=true dari E23 ke E25 "opleidingen"
R8. Association dengan isDirected=true dari E23 ke E26 "signaleringen"
R9. Specialization dari E23 ke E17
R10. Association dengan isDirected=true dari E17 ke E16 "rollen"
R11. Specialization dari E22 ke E17
R12. Association dengan isDirected=true dari E22 ke E17 "relaties"
