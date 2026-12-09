Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 11 hubungan.
Judul: AA_implementace

Elemen:
E1. ApplicationComponent "Podpora bezpilotního systému"
E2. Grouping "On-line přenos" (di dalam E1)
E3. ApplicationFunction "On-line zobrazení telemetrie" (di dalam E2)
E4. ApplicationFunction "Zobrazení FPV obrazu v reálném čase" (di dalam E2)
E5. ApplicationFunction "Nahrávání FPV obrazu" (di dalam E2)
E6. Grouping "Správa off-line dat" (di dalam E1)
E7. ApplicationFunction "Off-line zobrazení údajů telemetrie" (di dalam E6)
E8. ApplicationComponent "QGroundControl"
E9. ApplicationComponent "Companion"
E10. Grouping "Nastavení bezpilotního systému" (di dalam E1)
E11. ApplicationFunction "Přiřazení fyzických ovladačů funkcím" (di dalam E10)
E12. ApplicationFunction "Nastavení řídících povelů" (di dalam E10)
E13. ApplicationFunction "Záloha nastavení bezpilotního systému" (di dalam E10)
E14. Grouping "Nastavení firmware" (di dalam E1)
E15. ApplicationFunction "Nastavení parametrů palubního firmware" (di dalam E14)
E16. ApplicationFunction "Kalibrace" (di dalam E14)
E17. ApplicationFunction "Nastavení parametrů FW pozemní řídící jednotky" (di dalam E14)
E18. ApplicationFunction "Aktualizace palubního firmware" (di dalam E14)
E19. ApplicationFunction "Aktualizace firmware pozemní řídící jednotky" (di dalam E14)
E20. ApplicationFunction "Plánování letových úloh" (di dalam E1)
E21. ApplicationFunction "Plánování trasy" (di dalam E20)
E22. ApplicationFunction "Plánování výškového profilu letu" (di dalam E20)
E23. ApplicationFunction "Ovládání palubního příslušenství" (di dalam E20)
E24. ApplicationFunction "Sledování objektů" (di dalam E20)
E25. DataObject "Skripty letových úloh" (di dalam E20)

Hubungan:
R1. Realization dari E8 ke E3
R2. Realization dari E8 ke E10
R3. Realization dari E8 ke E15
R4. Realization dari E8 ke E18
R5. Realization dari E8 ke E16
R6. Realization dari E8 ke E20
R7. Realization dari E9 ke E6
R8. Realization dari E9 ke E10
R9. Realization dari E9 ke E17
R10. Realization dari E9 ke E19
R11. Realization dari E9 ke E3
