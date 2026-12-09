Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 36 hubungan.
Judul: Overeenkomsten

Elemen:
E1. Grouping "Informatiedomeinmodel Overeenkomsten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Contactmoment" (di dalam E1)
E5. DataObject "Betaalwijze" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. DataObject "Relatie" (di dalam E1)
E10. DataObject "Relatierol" (di dalam E1)
E11. DataObject "Prijscomponent" (di dalam E1)
E12. Label "Overeenkomsten" (di dalam E2)
E13. DataObject "Overeenkomstkoppeling" (di dalam E1)
E14. Label "Vastgoed" (di dalam E2)
E15. Label "Dossier" (di dalam E2)
E16. Label "Onderhoud" (di dalam E2)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. Label "Energie" (di dalam E2)
E19. DataObject "RelatieAdres" (di dalam E1)
E20. Label "Kwaliteit" (di dalam E2)
E21. DataObject "Overeenkomst" (di dalam E1)
E22. Label "Algemeen" (di dalam E2)
E23. DataObject "Garantie" (di dalam E1)
E24. DataObject "Afspraak" (di dalam E1)
E25. DataObject "Huuropzegging" (di dalam E1)
E26. DataObject "Eenheid" (di dalam E1)
E27. DataObject "Onderhoudsverzoek" (di dalam E1)
E28. DataObject "Huurovereenkomst" (di dalam E1)
E29. DataObject "Koopovereenkomst" (di dalam E1)
E30. DataObject "Serviceovereenkomst" (di dalam E1)
E31. DataObject "Onderhoudsovereenkomst" (di dalam E1)
E32. DataObject "Arbeidsovereenkomst" (di dalam E1)
E33. DataObject "Inschrijving" (di dalam E1)
E34. DataObject "Huurgeschil" (di dalam E1)
E35. DataObject "HuurgeschilActie" (di dalam E1)
E36. DataObject "HuurgeschilUitspraak" (di dalam E1)
E37. DataObject "Huurtoeslag" (di dalam E1)
E38. DataObject "Onderverhuur" (di dalam E1)
E39. DataObject "Onderhoudsorder" (di dalam E1)
E40. DataObject "Cluster" (di dalam E1)
E41. DataObject "CollectiefObject" (di dalam E1)
E42. DataObject "BouwkundigElement" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E35 ke E34 "huurgeschil"
R2. Association dengan isDirected=true dari E34 ke E4 "contactmomenten"
R3. Association dengan isDirected=true dari E34 ke E9 "relatie"
R4. Association dengan isDirected=true dari E34 ke E28 "huurovereenkomst"
R5. Association dengan isDirected=true dari E34 ke E36 "uitspraken"
R6. Association dengan isDirected=true dari E34 ke E35 "acties"
R7. Association dengan isDirected=true dari E31 ke E42 "bouwkundigElement"
R8. Association dengan isDirected=true dari E31 ke E39 "orders"
R9. Association dengan isDirected=true dari E31 ke E41 "collectiefObject"
R10. Association dengan isDirected=true dari E31 ke E40 "cluster"
R11. Specialization dari E31 ke E21
R12. Association dengan isDirected=true dari E36 ke E34 "huurgeschil"
R13. Specialization dari E30 ke E21
R14. Specialization dari E29 ke E21
R15. Association dengan isDirected=true dari E21 ke E4 "contactmomenten"
R16. Association dengan isDirected=true dari E21 ke E23 "garanties"
R17. Association dengan isDirected=true dari E21 ke E26 "eenheden"
R18. Association dengan isDirected=true dari E21 ke E11 "prijscomponenten"
R19. Association dengan isDirected=true dari E21 ke E27 "onderhoudsverzoeken"
R20. Association dengan isDirected=true dari E21 ke E9 "relaties"
R21. Association dengan isDirected=true dari E21 ke E5 "betaalwijzen"
R22. Association dengan isDirected=true dari E21 ke E21 "bovenliggendeOvereenkomst"
R23. Association dengan isDirected=true dari E28 ke E37 "huurtoeslagen"
R24. Association dengan isDirected=true dari E28 ke E34 "huurgeschillen"
R25. Specialization dari E28 ke E21
R26. Association dengan isDirected=true dari E28 ke E38 "onderverhuren"
R27. Association dengan isDirected=true dari E25 ke E9 "relaties"
R28. Association dengan isDirected=true dari E25 ke E21 "overeenkomst"
R29. Association dengan isDirected=true dari E25 ke E19 "nieuweAdressen"
R30. Association dengan isDirected=true dari E25 ke E24 "inspectieafspraken"
R31. Association dengan isDirected=true dari E25 ke E27 "onderhoudsverzoek"
R32. Association dengan isDirected=true dari E9 ke E21 "overeenkomsten"
R33. Association dengan isDirected=true dari E9 ke E10 "rollen"
R34. Association dengan isDirected=true dari E13 ke E21 "overeenkomsten"
R35. Specialization dari E32 ke E21
R36. Specialization dari E33 ke E21
