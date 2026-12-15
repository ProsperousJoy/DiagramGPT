Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 28 hubungan.
Judul: Organisatie

Elemen:
E1. Grouping "Informatiedomeinmodel Organisatie"
E2. Grouping "Legenda informatiedomeinen"
E3. DataObject "Relatierol" (di dalam E1)
E4. Label "Organisatie" (di dalam E2)
E5. Label "Financiën" (di dalam E2)
E6. Label "Projectontwikkeling" (di dalam E2)
E7. Label "Relaties" (di dalam E2)
E8. DataObject "Dossier" (di dalam E1)
E9. Label "Overeenkomsten" (di dalam E2)
E10. DataObject "Relatie" (di dalam E1)
E11. Label "Vastgoed" (di dalam E2)
E12. Label "Dossier" (di dalam E2)
E13. Label "Onderhoud" (di dalam E2)
E14. Label "Woonruimteverdeling" (di dalam E2)
E15. Label "Energie" (di dalam E2)
E16. Label "Kwaliteit" (di dalam E2)
E17. DataObject "Account" (di dalam E1)
E18. DataObject "NatuurlijkPersoon" (di dalam E1)
E19. DataObject "Overeenkomst" (di dalam E1)
E20. DataObject "Rechtspersoon" (di dalam E1)
E21. Label "Algemeen" (di dalam E2)
E22. DataObject "Arbeidsovereenkomst" (di dalam E1)
E23. DataObject "Medewerker" (di dalam E1)
E24. DataObject "Medewerkerrol" (di dalam E1)
E25. DataObject "PersoneleFunctie" (di dalam E1)
E26. DataObject "Organisatie" (di dalam E1)
E27. DataObject "OrganisatorischeEenheid" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E3 ke E10 "relatie"
R2. Association dengan isDirected=true dari E3 ke E10 "rolRelatie"
R3. Association dengan isDirected=true dari E10 ke E3 "rollen"
R4. Association dengan isDirected=true dari E10 ke E8 "dossier"
R5. Association dengan isDirected=true dari E10 ke E19 "overeenkomsten"
R6. Association dengan isDirected=true dari E17 ke E10 "relatie"
R7. Association dengan isDirected=true dari E18 ke E17 "Account"
R8. Specialization dari E18 ke E10
R9. Association dengan isDirected=true dari E18 ke E23 "medewerker"
R10. Association dengan isDirected=true dari E20 ke E10 "relaties"
R11. Specialization dari E20 ke E10
R12. Association dengan isDirected=true dari E20 ke E26 "organisatie"
R13. Association dengan isDirected=true dari E25 ke E26 "organisatie"
R14. Association dengan isDirected=true dari E25 ke E23 "medewerkers"
R15. Association dengan isDirected=true dari E26 ke E10 "relatie"
R16. Association dengan isDirected=true dari E26 ke E27 "organisatorischeEenheden"
R17. Association dengan isDirected=true dari E27 ke E26 "organisatie"
R18. Association dengan isDirected=true dari E27 ke E27 "bovenliggendeOrganisatorischeEenheid"
R19. Association dengan isDirected=true dari E27 ke E23 "medewerkers"
R20. Association dengan isDirected=true dari E23 ke E24 "rollen"
R21. Association dengan isDirected=true dari E23 ke E27 "organisatorischeEenheden"
R22. Association dengan isDirected=true dari E23 ke E25 "functies"
R23. Association dengan isDirected=true dari E23 ke E10 "relatie"
R24. Association dengan isDirected=true dari E24 ke E23 "medewerker"
R25. Specialization dari E22 ke E19
R26. Association dengan isDirected=true dari E22 ke E25 "functie"
R27. Association dengan isDirected=true dari E22 ke E27 "organisatorischeEenheid"
R28. Association dengan isDirected=true dari E22 ke E23 "medewerker"
