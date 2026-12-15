Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 18 relationships.
Title: Byznys architektura

Elements:
E1. Grouping "Typy letu"
E2. BusinessFunction "Let na přímou viditelnost" (inside E1)
E3. BusinessFunction "Let bez přímé viditelnosti" (inside E1)
E4. BusinessFunction "Let na autopilota" (inside E1)
E5. ApplicationFunction "On-line zobrazení telemetrie"
E6. ApplicationFunction "Plánování trasy"
E7. ApplicationFunction "Zobrazení FPV obrazu v reálném čase"
E8. ApplicationFunction "Plánování výškového profilu letu"
E9. Grouping "Kategorie využití"
E10. BusinessFunction "Rekreační létání" (inside E9)
E11. BusinessFunction "Soutěžní létání" (inside E9)
E12. BusinessFunction "Letecké práce" (inside E9)
E13. AndJunction "Junction"
E14. Grouping "Funkce"
E15. ApplicationFunction "Ovládání palubního příslušenství"
E16. BusinessFunction "Letecké fotografie" (inside E14)
E17. BusinessFunction "Snímkování země" (inside E14)
E18. BusinessFunction "Sledování objektů" (inside E14)
E19. ApplicationFunction "Sledování objektů"
E20. ApplicationFunction "Nahrávání FPV obrazu"
E21. BusinessFunction "Video ze vzduchu" (inside E14)
E22. BusinessFunction "Snímkování budov" (inside E14)
E23. BusinessFunction "Vyhledávání objektů" (inside E14)
E24. ApplicationFunction "Off-line zobrazení údajů telemetrie"
E25. BusinessFunction "Přeprava nákladu" (inside E14)
E26. BusinessFunction "Analýza letových výkonů" (inside E14)
E27. Grouping "Předpisy"
E28. Contract "Doplněk X" (inside E27)
E29. Contract "Soutěžní pravidla" (inside E27)

Relationships:
R1. Serving from E6 to E4
R2. Serving from E6 to E13
R3. Serving from E8 to E4
R4. Serving from E8 to E13
R5. Serving from E15 to E16
R6. Serving from E15 to E17
R7. Serving from E15 to E21
R8. Serving from E15 to E22
R9. Serving from E15 to E25
R10. Serving from E19 to E18
R11. Serving from E19 to E23
R12. Serving from E7 to E3
R13. Serving from E20 to E21
R14. Serving from E5 to E2
R15. Serving from E5 to E3
R16. Serving from E24 to E26
R17. Serving from E13 to E17
R18. Serving from E13 to E22
