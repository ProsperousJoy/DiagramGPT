Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 56 elements and 25 relationships.
Title: Onderhouden Eenheden

Elements:
E1. Grouping "Ketenproces Onderhouden Eenheden"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Crediteurenfunctie" (inside E2)
E4. BusinessFunction "Debiteurenfunctie" (inside E2)
E5. BusinessFunction "Inspectiefunctie" (inside E2)
E6. BusinessProcess "BP Bediening Klant" (inside E1)
E7. BusinessProcess "BP Meten Kwaliteit" (inside E1)
E8. BusinessProcess "BP Leveren Financiële Diensten" (inside E1)
E9. BusinessFunction "Klantbedieningsfunctie" (inside E2)
E10. BusinessProcess "Intake melding klant" (inside E6)
E11. BusinessProcess "Diagnose melding klant" (inside E6)
E12. BusinessProcess "Coördineren melding klant" (inside E6)
E13. BusinessProcess "Afstemming planning" (inside E6)
E14. BusinessProcess "Meten kwaliteit" (inside E6)
E15. BusinessProcess "Intake offerteopdracht" (inside E8)
E16. BusinessProcess "Offreren klant" (inside E8)
E17. BusinessProcess "Intake factuur" (inside E8)
E18. BusinessProcess "Betaalbaar stellen factuur" (inside E8)
E19. BusinessFunction "Onderhoudsfunctie" (inside E2)
E20. BusinessFunction "Onderhoudscontrolefunctie" (inside E2)
E21. BusinessFunction "Technische uitvoer functie" (inside E2)
E22. BusinessFunction "Technische uitvoer controle functie" (inside E2)
E23. BusinessFunction "Vastgoedgegevensbeheerfunctie" (inside E2)
E24. BusinessFunction "Woningwaarderingsfunctie" (inside E2)
E25. BusinessProcess "BP Regisseren Onderhoud" (inside E1)
E26. BusinessProcess "Intake onderhoudsverzoek" (inside E25)
E27. BusinessProcess "Plannen onderhoudsorder" (inside E25)
E28. BusinessProcess "Coördineren onderhoudsverzoek" (inside E25)
E29. BusinessProcess "Controleren oplevering" (inside E25)
E30. BusinessProcess "Organiseren inspectie" (inside E25)
E31. BusinessProcess "Beoordelen inspectierapport" (inside E25)
E32. BusinessProcess "Bepalen financiele afhandeling onderhoudsverzoek" (inside E25)
E33. BusinessProcess "Afhandelen onderhoudsverzoek" (inside E25)
E34. BusinessProcess "BP Verhuren Eenheden" (inside E1)
E35. BusinessProcess "BP Coördineren Project" (inside E1)
E36. BusinessProcess "BP Inspecteren Bouwdelen" (inside E1)
E37. BusinessProcess "Voorbereiding nieuwe verhuur" (inside E34)
E38. BusinessProcess "Intake inspectieopdracht" (inside E36)
E39. BusinessProcess "Plannen inspectie" (inside E36)
E40. BusinessProcess "Uitvoeren inspectie" (inside E36)
E41. BusinessProcess "Leveren inspectierapport" (inside E36)
E42. BusinessProcess "Afhandelen inspectie" (inside E36)
E43. BusinessProcess "BP Uitvoeren Onderhoudsorder" (inside E1)
E44. BusinessProcess "Intake onderhoudsorder" (inside E43)
E45. BusinessProcess "Voorcalculatie onderhoudsorder" (inside E43)
E46. BusinessProcess "Plannen onderhoudstaken" (inside E43)
E47. BusinessProcess "Bestellen materiaal" (inside E43)
E48. BusinessProcess "Uitvoeren onderhoudstaken" (inside E43)
E49. BusinessProcess "Registreren besteding" (inside E43)
E50. BusinessProcess "Controle uitvoer onderhoudsorder" (inside E43)
E51. BusinessProcess "Vaststellen vervolgorders" (inside E43)
E52. BusinessProcess "Afhandelen onderhoudsorder" (inside E43)
E53. BusinessProcess "BP Beheren Vastgoedgegevens" (inside E1)
E54. BusinessProcess "Administreren aanpassingen" (inside E53)
E55. BusinessProcess "Vaststellen woningwaardering" (inside E53)
E56. BusinessInteraction "Onderhoud"

Relationships:
R1. Triggering from E6 to E25 "Opvragen Onderhoudsverzoek"
R2. Triggering from E6 to E25 "Doorgeven onderhoudsverzoek"
R3. Triggering from E6 to E53 "Ophalen CollectiefObjecten"
R4. Triggering from E13 to E27 "Opvragen Afspraakopties"
R5. Triggering from E14 to E7
R6. Triggering from E16 to E6 "Doorgeven factuur voor huurder"
R7. Triggering from E34 to E26 "Doorgeven Onderhoudsverzoek mutatie"
R8. Triggering from E25 to E6 "Synchroniseren Onderhoudsverzoek"
R9. Triggering from E25 to E45 "Doorgeven Offerteaanvraag"
R10. Triggering from E25 to E45 "Doorgeven reactie offerte"
R11. Triggering from E27 to E46 "Opvragen Afspraakopties"
R12. Triggering from E28 to E43 "Doorgeven Onderhoudsorder"
R13. Triggering from E30 to E38 "Doorgeven Inspectieorder"
R14. Triggering from E32 to E15 "Doorgeven Offerte"
R15. Triggering from E43 to E25 "Doorgeven statuswijziging Onderhoudsorder"
R16. Triggering from E45 to E25 "Doorgeven offerte"
R17. Triggering from E49 to E54 "Bijwerken bouwkundige elementen"
R18. Triggering from E52 to E17 "Doorgeven Factuur voor uitvoer"
R19. Triggering from E36 to E30 "Doorgeven statuswijziging Inspectieorder"
R20. Triggering from E41 to E31 "Doorgeven Inspectierapport"
R21. Triggering from E42 to E17 "Doorgeven Factuur voor inspectie"
R22. Triggering from E53 to E6 "Synchroniseren CollectieveObjecten"
R23. Triggering from E35 to E26 "Omzetten plan naar Onderhoudsorders"
R24. Triggering from E7 to E14
R25. Composition from E56 to E1
