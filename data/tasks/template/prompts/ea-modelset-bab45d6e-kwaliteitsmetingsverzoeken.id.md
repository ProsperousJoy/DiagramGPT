Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 18 hubungan.
Judul: Kwaliteitsmetingsverzoeken

Elemen:
E1. DataObject "KMT: Kwaliteitsmetingsverzoeken"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Kwaliteitsmetingsverzoek" (di dalam E1)
E5. DataObject "Relatierol" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. DataObject "Relatie" (di dalam E1)
E10. DataObject "Contactgegeven" (di dalam E1)
E11. Label "Overeenkomsten" (di dalam E2)
E12. Label "Vastgoed" (di dalam E2)
E13. DataObject "Contactmoment" (di dalam E1)
E14. DataObject "Zaak" (di dalam E1)
E15. DataObject "Eenheid" (di dalam E1)
E16. DataObject "Onderhoudsverzoek" (di dalam E1)
E17. Label "Dossier" (di dalam E2)
E18. Label "Onderhoud" (di dalam E2)
E19. Label "Woonruimteverdeling" (di dalam E2)
E20. Label "Energie" (di dalam E2)
E21. DataObject "Overeenkomst" (di dalam E1)
E22. DataObject "Zaaktype" (di dalam E1)
E23. DataObject "Adres" (di dalam E1)
E24. DataObject "NatuurlijkPersoon" (di dalam E1)
E25. DataObject "Rechtspersoon" (di dalam E1)
E26. Label "Kwaliteit" (di dalam E2)
E27. Label "Algemeen" (di dalam E2)
E28. DataObject "Eenheidadres" (di dalam E1)
E29. DataObject "Huurovereenkomst" (di dalam E1)
E30. DataObject "Woonplaats" (di dalam E1)
E31. DataObject "Gemeente" (di dalam E1)
E32. DataObject "Wijk" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E4 ke E15 "eenheid"
R2. Association dengan isDirected=true dari E4 ke E21 "overeenkomst"
R3. Association dengan isDirected=true dari E4 ke E13 "contactmoment"
R4. Association dengan isDirected=true dari E4 ke E16 "onderhoudsverzoek"
R5. Association dengan isDirected=true dari E4 ke E14 "afgerondeZaak"
R6. Association dengan isDirected=true dari E4 ke E9 "teEnqueterenRelatie"
R7. Association dengan isDirected=true dari E4 ke E9 "relaties"
R8. Association dengan isDirected=true dari E9 ke E10 "contactgegevens"
R9. Association dengan isDirected=true dari E9 ke E5 "rollen"
R10. Association dengan isDirected=true dari E14 ke E22 "zaaktype"
R11. Association dengan isDirected=true dari E15 ke E23 "adres"
R12. Specialization dari E29 ke E21
R13. Specialization dari E24 ke E9
R14. Specialization dari E25 ke E9
R15. Association dengan isDirected=true dari E28 ke E31 "gemeente"
R16. Association dengan isDirected=true dari E28 ke E30 "woonplaats"
R17. Association dengan isDirected=true dari E28 ke E32 "wijk"
R18. Specialization dari E28 ke E23
