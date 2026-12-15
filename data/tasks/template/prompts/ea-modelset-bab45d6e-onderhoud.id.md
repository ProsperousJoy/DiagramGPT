Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 34 elemen dan 41 hubungan.
Judul: Onderhoud

Elemen:
E1. Grouping "Informatiedomeinmodel Onderhoud"
E2. Grouping "Legenda informatiedomeinen"
E3. DataObject "Contactmoment" (di dalam E1)
E4. Label "Organisatie" (di dalam E2)
E5. Label "Financiën" (di dalam E2)
E6. Label "Projectontwikkeling" (di dalam E2)
E7. DataObject "Eenheid" (di dalam E1)
E8. Label "Relaties" (di dalam E2)
E9. Label "Overeenkomsten" (di dalam E2)
E10. DataObject "Defect" (di dalam E1)
E11. DataObject "Onderhoudsverzoek" (di dalam E1)
E12. Label "Vastgoed" (di dalam E2)
E13. Label "Dossier" (di dalam E2)
E14. DataObject "Cluster" (di dalam E1)
E15. Label "Onderhoud" (di dalam E2)
E16. Label "Woonruimteverdeling" (di dalam E2)
E17. Label "Energie" (di dalam E2)
E18. DataObject "Onderhoudsverzoekverrekening" (di dalam E1)
E19. Label "Kwaliteit" (di dalam E2)
E20. DataObject "CollectiefObject" (di dalam E1)
E21. Label "Algemeen" (di dalam E2)
E22. DataObject "Afspraak" (di dalam E1)
E23. DataObject "Onderhoudsorder" (di dalam E1)
E24. DataObject "Inspectierapport" (di dalam E1)
E25. DataObject "BouwkundigElement" (di dalam E1)
E26. DataObject "Onderhoudsovereenkomst" (di dalam E1)
E27. DataObject "Onderhoudstaak" (di dalam E1)
E28. DataObject "Onderhoudstaakvoorcalculatie" (di dalam E1)
E29. DataObject "Offerte" (di dalam E1)
E30. DataObject "Standaardprijs" (di dalam E1)
E31. DataObject "Onderhoudsbesteding" (di dalam E1)
E32. DataObject "Debiteur" (di dalam E1)
E33. DataObject "Relatie" (di dalam E1)
E34. DataObject "Relatierol" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E24 ke E23 "inpectieOrder"
R2. Association dengan isDirected=true dari E24 ke E10 "geconstateerdeDefecten"
R3. Association dengan isDirected=true dari E24 ke E33 "relaties"
R4. Association dengan isDirected=true dari E24 ke E27 "voorgesteldeOnderhoudstaken"
R5. Association dengan isDirected=true dari E11 ke E33 "relaties"
R6. Association dengan isDirected=true dari E11 ke E23 "onderhoudsorders"
R7. Association dengan isDirected=true dari E11 ke E11 "gerelateerdeOnderhoudsverzoeken"
R8. Association dengan isDirected=true dari E11 ke E22 "voorkeursafspraken"
R9. Association dengan isDirected=true dari E11 ke E3 "contactmomenten"
R10. Association dengan isDirected=true dari E11 ke E10 "defecten"
R11. Association dengan isDirected=true dari E11 ke E18 "verrekeningen"
R12. Association dengan isDirected=true dari E31 ke E27 "onderhoudstaak"
R13. Association dengan isDirected=true dari E23 ke E33 "relaties"
R14. Association dengan isDirected=true dari E23 ke E10 "defecten"
R15. Association dengan isDirected=true dari E23 ke E27 "onderhoudstaken"
R16. Association dengan isDirected=true dari E23 ke E11 "onderhoudsverzoeken"
R17. Association dengan isDirected=true dari E23 ke E22 "afspraken"
R18. Association dengan isDirected=true dari E23 ke E26 "overeenkomst"
R19. Association dengan isDirected=true dari E23 ke E29 "offertes"
R20. Association dengan isDirected=true dari E23 ke E23 "bovenliggendeOrder"
R21. Association dengan isDirected=true dari E23 ke E32 "debiteur"
R22. Association dengan isDirected=true dari E28 ke E27 "onderhoudstaak"
R23. Association dengan isDirected=true dari E28 ke E30 "Standaardprijs"
R24. Association dengan isDirected=true dari E27 ke E31 "onderhoudsbestedingen"
R25. Association dengan isDirected=true dari E27 ke E33 "relaties"
R26. Association dengan isDirected=true dari E27 ke E11 "onderhoudsverzoek"
R27. Association dengan isDirected=true dari E27 ke E28 "voorcalculaties"
R28. Association dengan isDirected=true dari E27 ke E22 "afspraken"
R29. Association dengan isDirected=true dari E27 ke E23 "onderhoudsorder"
R30. Association dengan isDirected=true dari E10 ke E33 "relaties"
R31. Association dengan isDirected=true dari E10 ke E7 "eenheid"
R32. Association dengan isDirected=true dari E10 ke E14 "cluster"
R33. Association dengan isDirected=true dari E10 ke E25 "bouwkundigElement"
R34. Association dengan isDirected=true dari E10 ke E11 "onderhoudsverzoeken"
R35. Association dengan isDirected=true dari E10 ke E24 "inspectierapport"
R36. Association dengan isDirected=true dari E10 ke E20 "collectiefObject"
R37. Association dengan isDirected=true dari E30 ke E28 "onderhoudstaakVoorcalculaties"
R38. Association dengan isDirected=true dari E32 ke E33 "relatie"
R39. Association dengan isDirected=true dari E33 ke E34 "rollen"
R40. Association dengan isDirected=true dari E33 ke E11 "onderhoudsverzoeken"
R41. Association dengan isDirected=true dari E18 ke E23 "order"
