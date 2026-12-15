Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 11 relationships.
Title: AA_implementace

Elements:
E1. ApplicationComponent "Podpora bezpilotního systému"
E2. Grouping "On-line přenos" (inside E1)
E3. ApplicationFunction "On-line zobrazení telemetrie" (inside E2)
E4. ApplicationFunction "Zobrazení FPV obrazu v reálném čase" (inside E2)
E5. ApplicationFunction "Nahrávání FPV obrazu" (inside E2)
E6. Grouping "Správa off-line dat" (inside E1)
E7. ApplicationFunction "Off-line zobrazení údajů telemetrie" (inside E6)
E8. ApplicationComponent "QGroundControl"
E9. ApplicationComponent "Companion"
E10. Grouping "Nastavení bezpilotního systému" (inside E1)
E11. ApplicationFunction "Přiřazení fyzických ovladačů funkcím" (inside E10)
E12. ApplicationFunction "Nastavení řídících povelů" (inside E10)
E13. ApplicationFunction "Záloha nastavení bezpilotního systému" (inside E10)
E14. Grouping "Nastavení firmware" (inside E1)
E15. ApplicationFunction "Nastavení parametrů palubního firmware" (inside E14)
E16. ApplicationFunction "Kalibrace" (inside E14)
E17. ApplicationFunction "Nastavení parametrů FW pozemní řídící jednotky" (inside E14)
E18. ApplicationFunction "Aktualizace palubního firmware" (inside E14)
E19. ApplicationFunction "Aktualizace firmware pozemní řídící jednotky" (inside E14)
E20. ApplicationFunction "Plánování letových úloh" (inside E1)
E21. ApplicationFunction "Plánování trasy" (inside E20)
E22. ApplicationFunction "Plánování výškového profilu letu" (inside E20)
E23. ApplicationFunction "Ovládání palubního příslušenství" (inside E20)
E24. ApplicationFunction "Sledování objektů" (inside E20)
E25. DataObject "Skripty letových úloh" (inside E20)

Relationships:
R1. Realization from E8 to E3
R2. Realization from E8 to E10
R3. Realization from E8 to E15
R4. Realization from E8 to E18
R5. Realization from E8 to E16
R6. Realization from E8 to E20
R7. Realization from E9 to E6
R8. Realization from E9 to E10
R9. Realization from E9 to E17
R10. Realization from E9 to E19
R11. Realization from E9 to E3
