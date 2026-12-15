Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 56 elemen dan 25 hubungan.
Judul: Onderhouden Eenheden

Elemen:
E1. Grouping "Ketenproces Onderhouden Eenheden"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Crediteurenfunctie" (di dalam E2)
E4. BusinessFunction "Debiteurenfunctie" (di dalam E2)
E5. BusinessFunction "Inspectiefunctie" (di dalam E2)
E6. BusinessProcess "BP Bediening Klant" (di dalam E1)
E7. BusinessProcess "BP Meten Kwaliteit" (di dalam E1)
E8. BusinessProcess "BP Leveren Financiële Diensten" (di dalam E1)
E9. BusinessFunction "Klantbedieningsfunctie" (di dalam E2)
E10. BusinessProcess "Intake melding klant" (di dalam E6)
E11. BusinessProcess "Diagnose melding klant" (di dalam E6)
E12. BusinessProcess "Coördineren melding klant" (di dalam E6)
E13. BusinessProcess "Afstemming planning" (di dalam E6)
E14. BusinessProcess "Meten kwaliteit" (di dalam E6)
E15. BusinessProcess "Intake offerteopdracht" (di dalam E8)
E16. BusinessProcess "Offreren klant" (di dalam E8)
E17. BusinessProcess "Intake factuur" (di dalam E8)
E18. BusinessProcess "Betaalbaar stellen factuur" (di dalam E8)
E19. BusinessFunction "Onderhoudsfunctie" (di dalam E2)
E20. BusinessFunction "Onderhoudscontrolefunctie" (di dalam E2)
E21. BusinessFunction "Technische uitvoer functie" (di dalam E2)
E22. BusinessFunction "Technische uitvoer controle functie" (di dalam E2)
E23. BusinessFunction "Vastgoedgegevensbeheerfunctie" (di dalam E2)
E24. BusinessFunction "Woningwaarderingsfunctie" (di dalam E2)
E25. BusinessProcess "BP Regisseren Onderhoud" (di dalam E1)
E26. BusinessProcess "Intake onderhoudsverzoek" (di dalam E25)
E27. BusinessProcess "Plannen onderhoudsorder" (di dalam E25)
E28. BusinessProcess "Coördineren onderhoudsverzoek" (di dalam E25)
E29. BusinessProcess "Controleren oplevering" (di dalam E25)
E30. BusinessProcess "Organiseren inspectie" (di dalam E25)
E31. BusinessProcess "Beoordelen inspectierapport" (di dalam E25)
E32. BusinessProcess "Bepalen financiele afhandeling onderhoudsverzoek" (di dalam E25)
E33. BusinessProcess "Afhandelen onderhoudsverzoek" (di dalam E25)
E34. BusinessProcess "BP Verhuren Eenheden" (di dalam E1)
E35. BusinessProcess "BP Coördineren Project" (di dalam E1)
E36. BusinessProcess "BP Inspecteren Bouwdelen" (di dalam E1)
E37. BusinessProcess "Voorbereiding nieuwe verhuur" (di dalam E34)
E38. BusinessProcess "Intake inspectieopdracht" (di dalam E36)
E39. BusinessProcess "Plannen inspectie" (di dalam E36)
E40. BusinessProcess "Uitvoeren inspectie" (di dalam E36)
E41. BusinessProcess "Leveren inspectierapport" (di dalam E36)
E42. BusinessProcess "Afhandelen inspectie" (di dalam E36)
E43. BusinessProcess "BP Uitvoeren Onderhoudsorder" (di dalam E1)
E44. BusinessProcess "Intake onderhoudsorder" (di dalam E43)
E45. BusinessProcess "Voorcalculatie onderhoudsorder" (di dalam E43)
E46. BusinessProcess "Plannen onderhoudstaken" (di dalam E43)
E47. BusinessProcess "Bestellen materiaal" (di dalam E43)
E48. BusinessProcess "Uitvoeren onderhoudstaken" (di dalam E43)
E49. BusinessProcess "Registreren besteding" (di dalam E43)
E50. BusinessProcess "Controle uitvoer onderhoudsorder" (di dalam E43)
E51. BusinessProcess "Vaststellen vervolgorders" (di dalam E43)
E52. BusinessProcess "Afhandelen onderhoudsorder" (di dalam E43)
E53. BusinessProcess "BP Beheren Vastgoedgegevens" (di dalam E1)
E54. BusinessProcess "Administreren aanpassingen" (di dalam E53)
E55. BusinessProcess "Vaststellen woningwaardering" (di dalam E53)
E56. BusinessInteraction "Onderhoud"

Hubungan:
R1. Triggering dari E6 ke E25 "Opvragen Onderhoudsverzoek"
R2. Triggering dari E6 ke E25 "Doorgeven onderhoudsverzoek"
R3. Triggering dari E6 ke E53 "Ophalen CollectiefObjecten"
R4. Triggering dari E13 ke E27 "Opvragen Afspraakopties"
R5. Triggering dari E14 ke E7
R6. Triggering dari E16 ke E6 "Doorgeven factuur voor huurder"
R7. Triggering dari E34 ke E26 "Doorgeven Onderhoudsverzoek mutatie"
R8. Triggering dari E25 ke E6 "Synchroniseren Onderhoudsverzoek"
R9. Triggering dari E25 ke E45 "Doorgeven Offerteaanvraag"
R10. Triggering dari E25 ke E45 "Doorgeven reactie offerte"
R11. Triggering dari E27 ke E46 "Opvragen Afspraakopties"
R12. Triggering dari E28 ke E43 "Doorgeven Onderhoudsorder"
R13. Triggering dari E30 ke E38 "Doorgeven Inspectieorder"
R14. Triggering dari E32 ke E15 "Doorgeven Offerte"
R15. Triggering dari E43 ke E25 "Doorgeven statuswijziging Onderhoudsorder"
R16. Triggering dari E45 ke E25 "Doorgeven offerte"
R17. Triggering dari E49 ke E54 "Bijwerken bouwkundige elementen"
R18. Triggering dari E52 ke E17 "Doorgeven Factuur voor uitvoer"
R19. Triggering dari E36 ke E30 "Doorgeven statuswijziging Inspectieorder"
R20. Triggering dari E41 ke E31 "Doorgeven Inspectierapport"
R21. Triggering dari E42 ke E17 "Doorgeven Factuur voor inspectie"
R22. Triggering dari E53 ke E6 "Synchroniseren CollectieveObjecten"
R23. Triggering dari E35 ke E26 "Omzetten plan naar Onderhoudsorders"
R24. Triggering dari E7 ke E14
R25. Composition dari E56 ke E1
