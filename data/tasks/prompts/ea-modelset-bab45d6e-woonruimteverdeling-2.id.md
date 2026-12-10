Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 40 elemen dan 25 hubungan.
Judul: Woonruimteverdeling

Elemen:
E1. Grouping "Ketenproces Woonruimteverdeling"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Woonruimteverdeelfunctie" (di dalam E2)
E4. BusinessProcess "BP Beheren Vastgoedgegevens" (di dalam E1)
E5. BusinessProcess "BP Verhuren Eenheden" (di dalam E1)
E6. BusinessProcess "BP Beheren Overeenkomsten" (di dalam E1)
E7. BusinessProcess "BP Beheren Relatiegegevens" (di dalam E1)
E8. BusinessProcess "BP Afhandelen klacht en bezwaar" (di dalam E1)
E9. BusinessFunction "Vastgoedverhuurfunctie" (di dalam E2)
E10. BusinessFunction "Vastgoedverkoopfunctie" (di dalam E2)
E11. BusinessProcess "Verwerken vastgoedgegevens" (di dalam E4)
E12. BusinessProcess "Afhandelen huuropzegging" (di dalam E5)
E13. BusinessProcess "Aanbieden woning" (di dalam E5)
E14. BusinessProcess "Aangaan huurovereenkomst" (di dalam E5)
E15. BusinessProcess "Inschrijvingen beheren" (di dalam E6)
E16. BusinessProcess "Verwerken Relatiegegevens" (di dalam E7)
E17. BusinessProcess "Reclamaties afhandelen" (di dalam E8)
E18. BusinessFunction "Vastgoedgegevensbeheerfunctie" (di dalam E2)
E19. BusinessFunction "Overeenkomstbeheerfunctie" (di dalam E2)
E20. BusinessFunction "Klantbedieningsfunctie" (di dalam E2)
E21. BusinessFunction "Relatiebeheerfunctie" (di dalam E2)
E22. BusinessFunction "Reclamatiefunctie" (di dalam E2)
E23. BusinessProcess "BP Registreren Eenheden" (di dalam E1)
E24. BusinessProcess "BP Matchen Eenheden" (di dalam E1)
E25. BusinessProcess "Onderhouden basisgegevens" (di dalam E23)
E26. BusinessProcess "Inschrijven woningzoekenden" (di dalam E24)
E27. BusinessProcess "Beheren Punten" (di dalam E24)
E28. BusinessProcess "Publiceren vastgoed" (di dalam E24)
E29. BusinessProcess "Matchen vastgoed" (di dalam E24)
E30. BusinessProcess "Aanbieden vastgoed" (di dalam E24)
E31. BusinessProcess "BP Ontwikkelen Eenheden" (di dalam E1)
E32. BusinessProcess "BP Verkopen Eenheden" (di dalam E1)
E33. BusinessProcess "BP Registreren Punten" (di dalam E1)
E34. BusinessProcess "BP Bediening Klant" (di dalam E1)
E35. BusinessProcess "In exploitatie nemen vastgoed" (di dalam E31)
E36. BusinessProcess "Advertentie plaatsen" (di dalam E32)
E37. BusinessProcess "Voorbereiden verkoop" (di dalam E32)
E38. BusinessProcess "Puntenberekenen" (di dalam E33)
E39. BusinessProcess "Sanctiebeleid uitvoeren" (di dalam E33)
E40. BusinessInteraction "Woonruimteverdeling"

Hubungan:
R1. Triggering dari E11 ke E25 "Wijziging vastgoedgegevens"
R2. Triggering dari E12 ke E28 "Beschikbaar melden vastgoed"
R3. Triggering dari E12 ke E28 "Publiceren vastgoed"
R4. Triggering dari E14 ke E30 "Kandidaat afgewezen"
R5. Triggering dari E14 ke E30 "Toegewezen eenheid voor kandidaat"
R6. Triggering dari E24 ke E7 "Doorgeven relatiegegevens"
R7. Triggering dari E28 ke E34 "Ophalen Publicaties"
R8. Triggering dari E29 ke E13 "Kandidaat voor aanbieden"
R9. Triggering dari E29 ke E37 "Kandidaat voor aanbieden"
R10. Triggering dari E30 ke E14 "Kandidaat voor Toewijzen"
R11. Triggering dari E26 ke E15 "Doorgeven Inschrijving"
R12. Triggering dari E26 ke E15 "Koppelen inschrijvingen"
R13. Triggering dari E27 ke E38 "Doorgeven Puntengebeurtenissen"
R14. Triggering dari E35 ke E25 "In exploitatie nemen vastgoed"
R15. Triggering dari E36 ke E28 "Publiceren vastgoed"
R16. Triggering dari E15 ke E26 "Inschrijving gekoppeld"
R17. Triggering dari E38 ke E26 "Opvragen Puntenberekening"
R18. Triggering dari E38 ke E27 "Opvragen puntenmutatie opbouw"
R19. Triggering dari E39 ke E27 "Opvragen sancties"
R20. Triggering dari E7 ke E24 "Opvragen Relatiegegevens"
R21. Triggering dari E34 ke E28 "Doorgeven Reacties"
R22. Association dengan isDirected=true dari E17 ke E30 "Ophalen Aanbieding"
R23. Association dengan isDirected=true dari E17 ke E39 "Ophalen sancties"
R24. Association dengan isDirected=true dari E17 ke E39 "Ophalen Klacht bij puntenaftrek"
R25. Composition dari E40 ke E1
