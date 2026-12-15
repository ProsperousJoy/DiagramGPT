Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 13 relationships.
Title: Sportovní létání

Elements:
E1. Grouping "Sportovní využití bezpilotních systémů"
E2. ApplicationInterface "Desktopová aplikace"
E3. ApplicationInterface "Mobilní aplikace"
E4. ApplicationComponent "Podpora bezpilotního systému"
E5. Grouping "On-line přenos" (inside E4)
E6. ApplicationFunction "On-line zobrazení telemetrie" (inside E5)
E7. ApplicationFunction "Zobrazení FPV obrazu v reálném čase" (inside E5)
E8. ApplicationFunction "Nahrávání FPV obrazu" (inside E5)
E9. Grouping "Správa off-line dat" (inside E4)
E10. ApplicationFunction "Off-line zobrazení údajů telemetrie" (inside E9)
E11. Node "Pozemní řídící jednotka"
E12. Grouping "Nastavení bezpilotního systému" (inside E4)
E13. TechnologyFunction "Příjem FPV obrazu" (inside E11)
E14. ApplicationFunction "Přiřazení fyzických ovladačů funkcím" (inside E12)
E15. ApplicationFunction "Nastavení řídících povelů" (inside E12)
E16. ApplicationFunction "Záloha nastavení bezpilotního systému" (inside E12)
E17. Node "Palubní řídící jednotka"
E18. TechnologyFunction "Příjem telemetrických údajů" (inside E11)
E19. TechnologyFunction "Kalibrace" (inside E17)
E20. Grouping "Nastavení firmware" (inside E4)
E21. ApplicationFunction "Nastavení parametrů palubního firmware" (inside E20)
E22. ApplicationFunction "Kalibrace" (inside E20)
E23. ApplicationFunction "Nastavení parametrů FW pozemní řídící jednotky" (inside E20)
E24. Artifact "Nastavení bezpilotního systému" (inside E11)
E25. Artifact "Parametry palubního firmware" (inside E17)
E26. ApplicationFunction "Aktualizace palubního firmware" (inside E20)
E27. ApplicationFunction "Aktualizace firmware pozemní řídící jednotky" (inside E20)
E28. SystemSoftware "Firmware pozemní řídící jednotky" (inside E11)
E29. SystemSoftware "Firmware palubní řídící jednotky" (inside E17)

Relationships:
R1. Composition from E4 to E3
R2. Composition from E4 to E2
R3. Access with accessType=Write from E12 to E24
R4. Access with accessType=Write from E21 to E25
R5. Access with accessType=Write from E23 to E24
R6. Triggering from E26 to E29
R7. Triggering from E27 to E28
R8. Triggering from E22 to E19
R9. Association from E29 to E25
R10. Serving from E18 to E10
R11. Serving from E18 to E5
R12. Serving from E13 to E5
R13. Association from E24 to E28
