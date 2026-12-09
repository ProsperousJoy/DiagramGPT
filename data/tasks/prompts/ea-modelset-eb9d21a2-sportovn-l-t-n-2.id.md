Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 13 hubungan.
Judul: Sportovní létání

Elemen:
E1. Grouping "Sportovní využití bezpilotních systémů"
E2. ApplicationInterface "Desktopová aplikace"
E3. ApplicationInterface "Mobilní aplikace"
E4. ApplicationComponent "Podpora bezpilotního systému"
E5. Grouping "On-line přenos" (di dalam E4)
E6. ApplicationFunction "On-line zobrazení telemetrie" (di dalam E5)
E7. ApplicationFunction "Zobrazení FPV obrazu v reálném čase" (di dalam E5)
E8. ApplicationFunction "Nahrávání FPV obrazu" (di dalam E5)
E9. Grouping "Správa off-line dat" (di dalam E4)
E10. ApplicationFunction "Off-line zobrazení údajů telemetrie" (di dalam E9)
E11. Node "Pozemní řídící jednotka"
E12. Grouping "Nastavení bezpilotního systému" (di dalam E4)
E13. TechnologyFunction "Příjem FPV obrazu" (di dalam E11)
E14. ApplicationFunction "Přiřazení fyzických ovladačů funkcím" (di dalam E12)
E15. ApplicationFunction "Nastavení řídících povelů" (di dalam E12)
E16. ApplicationFunction "Záloha nastavení bezpilotního systému" (di dalam E12)
E17. Node "Palubní řídící jednotka"
E18. TechnologyFunction "Příjem telemetrických údajů" (di dalam E11)
E19. TechnologyFunction "Kalibrace" (di dalam E17)
E20. Grouping "Nastavení firmware" (di dalam E4)
E21. ApplicationFunction "Nastavení parametrů palubního firmware" (di dalam E20)
E22. ApplicationFunction "Kalibrace" (di dalam E20)
E23. ApplicationFunction "Nastavení parametrů FW pozemní řídící jednotky" (di dalam E20)
E24. Artifact "Nastavení bezpilotního systému" (di dalam E11)
E25. Artifact "Parametry palubního firmware" (di dalam E17)
E26. ApplicationFunction "Aktualizace palubního firmware" (di dalam E20)
E27. ApplicationFunction "Aktualizace firmware pozemní řídící jednotky" (di dalam E20)
E28. SystemSoftware "Firmware pozemní řídící jednotky" (di dalam E11)
E29. SystemSoftware "Firmware palubní řídící jednotky" (di dalam E17)

Hubungan:
R1. Composition dari E4 ke E3
R2. Composition dari E4 ke E2
R3. Access dengan accessType=Write dari E12 ke E24
R4. Access dengan accessType=Write dari E21 ke E25
R5. Access dengan accessType=Write dari E23 ke E24
R6. Triggering dari E26 ke E29
R7. Triggering dari E27 ke E28
R8. Triggering dari E22 ke E19
R9. Association dari E29 ke E25
R10. Serving dari E18 ke E10
R11. Serving dari E18 ke E5
R12. Serving dari E13 ke E5
R13. Association dari E24 ke E28
