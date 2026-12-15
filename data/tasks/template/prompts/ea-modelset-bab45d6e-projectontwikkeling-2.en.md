Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 38 elements and 14 relationships.
Title: Projectontwikkeling

Elements:
E1. Grouping "Ketenproces Ontwikkeling Eenheden"
E2. Grouping "Legenda bedrijfsfuncties"
E3. BusinessFunction "Crediteurenfunctie" (inside E2)
E4. BusinessFunction "Debiteurenfunctie" (inside E2)
E5. BusinessProcess "BP Sturing Vastgoed" (inside E1)
E6. BusinessProcess "BP Aanbesteden Opdracht" (inside E1)
E7. BusinessProcess "BP Beheren Overeenkomsten" (inside E1)
E8. BusinessFunction "Inspectiefunctie" (inside E2)
E9. BusinessProcess "WP Vaststellen gewenste kwaliteit" (inside E5)
E10. BusinessProcess "WP Opdracht geven project" (inside E5)
E11. BusinessProcess "WP Besluitvorming fasedocument" (inside E5)
E12. BusinessProcess "WP Bijstellen budget" (inside E5)
E13. BusinessProcess "WP Offerteaanvraag uitzetten" (inside E6)
E14. BusinessProcess "WP beoordelen offertes" (inside E6)
E15. BusinessProcess "WP Gunning opdracht" (inside E6)
E16. BusinessProcess "WP Contracteren" (inside E7)
E17. BusinessFunction "Klantbedieningsfunctie" (inside E2)
E18. BusinessFunction "Onderhoudsfunctie" (inside E2)
E19. BusinessFunction "Onderhoudscontrolefunctie" (inside E2)
E20. BusinessFunction "Technische uitvoer functie" (inside E2)
E21. BusinessFunction "Technische uitvoer controle functie" (inside E2)
E22. BusinessFunction "Vastgoedgegevensbeheerfunctie" (inside E2)
E23. BusinessProcess "BP Vaststellen Onderhoudsplan" (inside E1)
E24. BusinessProcess "BP Coördineren Project" (inside E1)
E25. BusinessFunction "Woningwaarderingsfunctie" (inside E2)
E26. BusinessProcess "WP Conditiemeten" (inside E23)
E27. BusinessProcess "WP Onderhouden MJO" (inside E23)
E28. BusinessProcess "WP Vaststellen jaarschijf" (inside E23)
E29. BusinessProcess "WP Intake projectopdracht" (inside E24)
E30. BusinessProcess "WP initieren fase" (inside E24)
E31. BusinessProcess "WP Bewaking fase" (inside E24)
E32. BusinessProcess "WP afsluiten fase" (inside E24)
E33. BusinessFunction "Bouwkundigfunctie" (inside E2)
E34. BusinessProcess "BP Regisseren Onderhoud" (inside E1)
E35. BusinessProcess "BP Uitvoeren Projectontwikkeling" (inside E1)
E36. BusinessProcess "BP Beheren Vastgoedgegevens" (inside E1)
E37. BusinessProcess "BP Matchen Eenheden" (inside E1)
E38. BusinessInteraction "Projectontwikkeling"

Relationships:
R1. Triggering from E30 to E34 "Doorgeven onderhoudsopdrachten"
R2. Triggering from E30 to E35 "Doorgeven Opdracht uitvoering fase"
R3. Triggering from E31 to E12
R4. Triggering from E31 to E36 "Bijwerken vastgoedgegevens"
R5. Triggering from E32 to E11 "Doorgeven fasedocument"
R6. Triggering from E9 to E27 "Bijgewerkt kwaliteitsplan"
R7. Triggering from E10 to E29 "Doorgeven projectopdracht"
R8. Triggering from E11 to E30 "Starten fase"
R9. Flow from E11 to E12
R10. Triggering from E28 to E29 "Doorgeven projectopdracht"
R11. Triggering from E35 to E31 "Doorgeven voortgang"
R12. Triggering from E15 to E16 "Start contractering"
R13. Triggering from E36 to E37 "In exploitatie nemen vastgoed"
R14. Composition from E38 to E1
