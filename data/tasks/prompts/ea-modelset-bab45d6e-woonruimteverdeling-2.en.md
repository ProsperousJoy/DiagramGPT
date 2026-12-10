Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 40 elements and 25 relationships.
Title: Woonruimteverdeling

Elements:
E1. Grouping "Ketenproces Woonruimteverdeling"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Woonruimteverdeelfunctie" (inside E2)
E4. BusinessProcess "BP Beheren Vastgoedgegevens" (inside E1)
E5. BusinessProcess "BP Verhuren Eenheden" (inside E1)
E6. BusinessProcess "BP Beheren Overeenkomsten" (inside E1)
E7. BusinessProcess "BP Beheren Relatiegegevens" (inside E1)
E8. BusinessProcess "BP Afhandelen klacht en bezwaar" (inside E1)
E9. BusinessFunction "Vastgoedverhuurfunctie" (inside E2)
E10. BusinessFunction "Vastgoedverkoopfunctie" (inside E2)
E11. BusinessProcess "Verwerken vastgoedgegevens" (inside E4)
E12. BusinessProcess "Afhandelen huuropzegging" (inside E5)
E13. BusinessProcess "Aanbieden woning" (inside E5)
E14. BusinessProcess "Aangaan huurovereenkomst" (inside E5)
E15. BusinessProcess "Inschrijvingen beheren" (inside E6)
E16. BusinessProcess "Verwerken Relatiegegevens" (inside E7)
E17. BusinessProcess "Reclamaties afhandelen" (inside E8)
E18. BusinessFunction "Vastgoedgegevensbeheerfunctie" (inside E2)
E19. BusinessFunction "Overeenkomstbeheerfunctie" (inside E2)
E20. BusinessFunction "Klantbedieningsfunctie" (inside E2)
E21. BusinessFunction "Relatiebeheerfunctie" (inside E2)
E22. BusinessFunction "Reclamatiefunctie" (inside E2)
E23. BusinessProcess "BP Registreren Eenheden" (inside E1)
E24. BusinessProcess "BP Matchen Eenheden" (inside E1)
E25. BusinessProcess "Onderhouden basisgegevens" (inside E23)
E26. BusinessProcess "Inschrijven woningzoekenden" (inside E24)
E27. BusinessProcess "Beheren Punten" (inside E24)
E28. BusinessProcess "Publiceren vastgoed" (inside E24)
E29. BusinessProcess "Matchen vastgoed" (inside E24)
E30. BusinessProcess "Aanbieden vastgoed" (inside E24)
E31. BusinessProcess "BP Ontwikkelen Eenheden" (inside E1)
E32. BusinessProcess "BP Verkopen Eenheden" (inside E1)
E33. BusinessProcess "BP Registreren Punten" (inside E1)
E34. BusinessProcess "BP Bediening Klant" (inside E1)
E35. BusinessProcess "In exploitatie nemen vastgoed" (inside E31)
E36. BusinessProcess "Advertentie plaatsen" (inside E32)
E37. BusinessProcess "Voorbereiden verkoop" (inside E32)
E38. BusinessProcess "Puntenberekenen" (inside E33)
E39. BusinessProcess "Sanctiebeleid uitvoeren" (inside E33)
E40. BusinessInteraction "Woonruimteverdeling"

Relationships:
R1. Triggering from E11 to E25 "Wijziging vastgoedgegevens"
R2. Triggering from E12 to E28 "Beschikbaar melden vastgoed"
R3. Triggering from E12 to E28 "Publiceren vastgoed"
R4. Triggering from E14 to E30 "Kandidaat afgewezen"
R5. Triggering from E14 to E30 "Toegewezen eenheid voor kandidaat"
R6. Triggering from E24 to E7 "Doorgeven relatiegegevens"
R7. Triggering from E28 to E34 "Ophalen Publicaties"
R8. Triggering from E29 to E13 "Kandidaat voor aanbieden"
R9. Triggering from E29 to E37 "Kandidaat voor aanbieden"
R10. Triggering from E30 to E14 "Kandidaat voor Toewijzen"
R11. Triggering from E26 to E15 "Doorgeven Inschrijving"
R12. Triggering from E26 to E15 "Koppelen inschrijvingen"
R13. Triggering from E27 to E38 "Doorgeven Puntengebeurtenissen"
R14. Triggering from E35 to E25 "In exploitatie nemen vastgoed"
R15. Triggering from E36 to E28 "Publiceren vastgoed"
R16. Triggering from E15 to E26 "Inschrijving gekoppeld"
R17. Triggering from E38 to E26 "Opvragen Puntenberekening"
R18. Triggering from E38 to E27 "Opvragen puntenmutatie opbouw"
R19. Triggering from E39 to E27 "Opvragen sancties"
R20. Triggering from E7 to E24 "Opvragen Relatiegegevens"
R21. Triggering from E34 to E28 "Doorgeven Reacties"
R22. Association with isDirected=true from E17 to E30 "Ophalen Aanbieding"
R23. Association with isDirected=true from E17 to E39 "Ophalen sancties"
R24. Association with isDirected=true from E17 to E39 "Ophalen Klacht bij puntenaftrek"
R25. Composition from E40 to E1
