Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 38 elemen dan 14 hubungan.
Judul: Projectontwikkeling

Elemen:
E1. Grouping "Ketenproces Ontwikkeling Eenheden"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Crediteurenfunctie" (di dalam E2)
E4. BusinessFunction "Debiteurenfunctie" (di dalam E2)
E5. BusinessProcess "BP Sturing Vastgoed" (di dalam E1)
E6. BusinessProcess "BP Aanbesteden Opdracht" (di dalam E1)
E7. BusinessProcess "BP Beheren Overeenkomsten" (di dalam E1)
E8. BusinessFunction "Inspectiefunctie" (di dalam E2)
E9. BusinessProcess "WP Vaststellen gewenste kwaliteit" (di dalam E5)
E10. BusinessProcess "WP Opdracht geven project" (di dalam E5)
E11. BusinessProcess "WP Besluitvorming fasedocument" (di dalam E5)
E12. BusinessProcess "WP Bijstellen budget" (di dalam E5)
E13. BusinessProcess "WP Offerteaanvraag uitzetten" (di dalam E6)
E14. BusinessProcess "WP beoordelen offertes" (di dalam E6)
E15. BusinessProcess "WP Gunning opdracht" (di dalam E6)
E16. BusinessProcess "WP Contracteren" (di dalam E7)
E17. BusinessFunction "Klantbedieningsfunctie" (di dalam E2)
E18. BusinessFunction "Onderhoudsfunctie" (di dalam E2)
E19. BusinessFunction "Onderhoudscontrolefunctie" (di dalam E2)
E20. BusinessFunction "Technische uitvoer functie" (di dalam E2)
E21. BusinessFunction "Technische uitvoer controle functie" (di dalam E2)
E22. BusinessFunction "Vastgoedgegevensbeheerfunctie" (di dalam E2)
E23. BusinessProcess "BP Vaststellen Onderhoudsplan" (di dalam E1)
E24. BusinessProcess "BP Coördineren Project" (di dalam E1)
E25. BusinessFunction "Woningwaarderingsfunctie" (di dalam E2)
E26. BusinessProcess "WP Conditiemeten" (di dalam E23)
E27. BusinessProcess "WP Onderhouden MJO" (di dalam E23)
E28. BusinessProcess "WP Vaststellen jaarschijf" (di dalam E23)
E29. BusinessProcess "WP Intake projectopdracht" (di dalam E24)
E30. BusinessProcess "WP initieren fase" (di dalam E24)
E31. BusinessProcess "WP Bewaking fase" (di dalam E24)
E32. BusinessProcess "WP afsluiten fase" (di dalam E24)
E33. BusinessFunction "Bouwkundigfunctie" (di dalam E2)
E34. BusinessProcess "BP Regisseren Onderhoud" (di dalam E1)
E35. BusinessProcess "BP Uitvoeren Projectontwikkeling" (di dalam E1)
E36. BusinessProcess "BP Beheren Vastgoedgegevens" (di dalam E1)
E37. BusinessProcess "BP Matchen Eenheden" (di dalam E1)
E38. BusinessInteraction "Projectontwikkeling"

Hubungan:
R1. Triggering dari E30 ke E34 "Doorgeven onderhoudsopdrachten"
R2. Triggering dari E30 ke E35 "Doorgeven Opdracht uitvoering fase"
R3. Triggering dari E31 ke E12
R4. Triggering dari E31 ke E36 "Bijwerken vastgoedgegevens"
R5. Triggering dari E32 ke E11 "Doorgeven fasedocument"
R6. Triggering dari E9 ke E27 "Bijgewerkt kwaliteitsplan"
R7. Triggering dari E10 ke E29 "Doorgeven projectopdracht"
R8. Triggering dari E11 ke E30 "Starten fase"
R9. Flow dari E11 ke E12
R10. Triggering dari E28 ke E29 "Doorgeven projectopdracht"
R11. Triggering dari E35 ke E31 "Doorgeven voortgang"
R12. Triggering dari E15 ke E16 "Start contractering"
R13. Triggering dari E36 ke E37 "In exploitatie nemen vastgoed"
R14. Composition dari E38 ke E1
