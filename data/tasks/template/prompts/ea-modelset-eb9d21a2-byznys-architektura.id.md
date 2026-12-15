Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 18 hubungan.
Judul: Byznys architektura

Elemen:
E1. Grouping "Typy letu"
E2. BusinessFunction "Let na přímou viditelnost" (di dalam E1)
E3. BusinessFunction "Let bez přímé viditelnosti" (di dalam E1)
E4. BusinessFunction "Let na autopilota" (di dalam E1)
E5. ApplicationFunction "On-line zobrazení telemetrie"
E6. ApplicationFunction "Plánování trasy"
E7. ApplicationFunction "Zobrazení FPV obrazu v reálném čase"
E8. ApplicationFunction "Plánování výškového profilu letu"
E9. Grouping "Kategorie využití"
E10. BusinessFunction "Rekreační létání" (di dalam E9)
E11. BusinessFunction "Soutěžní létání" (di dalam E9)
E12. BusinessFunction "Letecké práce" (di dalam E9)
E13. AndJunction "Junction"
E14. Grouping "Funkce"
E15. ApplicationFunction "Ovládání palubního příslušenství"
E16. BusinessFunction "Letecké fotografie" (di dalam E14)
E17. BusinessFunction "Snímkování země" (di dalam E14)
E18. BusinessFunction "Sledování objektů" (di dalam E14)
E19. ApplicationFunction "Sledování objektů"
E20. ApplicationFunction "Nahrávání FPV obrazu"
E21. BusinessFunction "Video ze vzduchu" (di dalam E14)
E22. BusinessFunction "Snímkování budov" (di dalam E14)
E23. BusinessFunction "Vyhledávání objektů" (di dalam E14)
E24. ApplicationFunction "Off-line zobrazení údajů telemetrie"
E25. BusinessFunction "Přeprava nákladu" (di dalam E14)
E26. BusinessFunction "Analýza letových výkonů" (di dalam E14)
E27. Grouping "Předpisy"
E28. Contract "Doplněk X" (di dalam E27)
E29. Contract "Soutěžní pravidla" (di dalam E27)

Hubungan:
R1. Serving dari E6 ke E4
R2. Serving dari E6 ke E13
R3. Serving dari E8 ke E4
R4. Serving dari E8 ke E13
R5. Serving dari E15 ke E16
R6. Serving dari E15 ke E17
R7. Serving dari E15 ke E21
R8. Serving dari E15 ke E22
R9. Serving dari E15 ke E25
R10. Serving dari E19 ke E18
R11. Serving dari E19 ke E23
R12. Serving dari E7 ke E3
R13. Serving dari E20 ke E21
R14. Serving dari E5 ke E2
R15. Serving dari E5 ke E3
R16. Serving dari E24 ke E26
R17. Serving dari E13 ke E17
R18. Serving dari E13 ke E22
