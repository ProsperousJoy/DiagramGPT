Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 18 relationships.
Title: Sportovní létání

Elements:
E1. Grouping "Sportovní využití bezpilotních systémů"
E2. Node "Pozemní řídící jednotka" (inside E1)
E3. Node "Palubní řídící jednotka" (inside E1)
E4. TechnologyFunction "Příjem FPV obrazu" (inside E2)
E5. TechnologyFunction "Zpracování FPV obrazu" (inside E3)
E6. Path "Přenos obrazu FPV" (inside E1)
E7. TechnologyFunction "Příjem telemetrických údajů" (inside E2)
E8. TechnologyFunction "Zpracování telemetrických údajů" (inside E3)
E9. Path "Přenos telemetrie" (inside E1)
E10. TechnologyFunction "Vysílání povelů pilota" (inside E2)
E11. TechnologyFunction "Kalibrace" (inside E3)
E12. TechnologyFunction "Příjem povelů pilota" (inside E3)
E13. Path "Přenos řídících povelů" (inside E1)
E14. Artifact "Nastavení bezpilotního systému" (inside E2)
E15. TechnologyFunction "Zpracování řídících povelů" (inside E3)
E16. TechnologyFunction "Stabilizace letadla" (inside E3)
E17. SystemSoftware "Firmware pozemní řídící jednotky" (inside E2)
E18. SystemSoftware "Firmware palubní řídící jednotky" (inside E3)
E19. Artifact "Parametry palubního firmware" (inside E3)
E20. Device "Bezpilotní letadlo" (inside E1)
E21. Device "Pozemní řídící stanice" (inside E1)
E22. Device "Senzory" (inside E1)
E23. Device "FPV kamera" (inside E1)
E24. Device "FPV zobrazovač" (inside E1)

Relationships:
R1. Assignment from E9 to E7
R2. Assignment from E9 to E8
R3. Aggregation from E21 to E2
R4. Assignment from E23 to E5
R5. Assignment from E13 to E10
R6. Assignment from E13 to E12
R7. Aggregation from E13 to E9
R8. Assignment from E6 to E5
R9. Assignment from E6 to E4
R10. Aggregation from E20 to E3
R11. Aggregation from E20 to E22
R12. Aggregation from E20 to E23
R13. Association from E14 to E17
R14. Assignment from E24 to E4
R15. Association from E18 to E19
R16. Serving from E8 to E5
R17. Association from E8 to E11
R18. Assignment from E22 to E8
