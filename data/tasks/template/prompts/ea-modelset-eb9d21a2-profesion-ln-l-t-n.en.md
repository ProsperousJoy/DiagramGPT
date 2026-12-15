Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 26 relationships.
Title: Profesionální létání

Elements:
E1. Grouping "Profesionální využití bezpilotních systémů"
E2. Node "Palubní řídící jednotka" (inside E1)
E3. Node "Pozemní řídící jednotka" (inside E1)
E4. TechnologyFunction "Příjem FPV obrazu" (inside E3)
E5. TechnologyFunction "Zpracování FPV obrazu" (inside E2)
E6. Path "Přenos obrazu FPV" (inside E1)
E7. TechnologyFunction "Příjem telemetrických údajů" (inside E3)
E8. TechnologyFunction "Zpracování telemetrických údajů" (inside E2)
E9. TechnologyFunction "Kalibrace" (inside E2)
E10. Path "Přenos telemetrie" (inside E1)
E11. TechnologyFunction "Vysílání povelů pilota" (inside E3)
E12. TechnologyFunction "Autopilot" (inside E2)
E13. TechnologyFunction "Příjem povelů pilota" (inside E2)
E14. Path "Přenos řídících povelů" (inside E1)
E15. TechnologyFunction "Řízení palubního příslušenství" (inside E2)
E16. TechnologyFunction "Řízení letových módů" (inside E3)
E17. TechnologyFunction "Zpracování řídících povelů" (inside E2)
E18. TechnologyFunction "Stabilizace letadla" (inside E2)
E19. Path "Přenos řízení palubního příslušenství" (inside E1)
E20. TechnologyFunction "Ovládání palubního příslušenství" (inside E3)
E21. SystemSoftware "Firmware palubní řídící jednotky" (inside E2)
E22. Artifact "Parametry palubního firmware" (inside E2)
E23. Artifact "Nastavení bezpilotního systému" (inside E3)
E24. SystemSoftware "Firmware pozemní řídící jednotky" (inside E3)
E25. Device "Bezpilotní letadlo" (inside E1)
E26. Device "Pozemní řídící stanice" (inside E1)
E27. Device "Senzory" (inside E1)
E28. Device "FPV kamera" (inside E1)
E29. Device "FPV zobrazovač" (inside E1)
E30. Device "Palubní příslušenství" (inside E1)
E31. Device "Řídící stanice palubního příslušenství" (inside E1)

Relationships:
R1. Assignment from E10 to E7
R2. Assignment from E10 to E8
R3. Assignment from E6 to E5
R4. Assignment from E6 to E4
R5. Assignment from E31 to E20
R6. Aggregation from E25 to E2
R7. Aggregation from E25 to E27
R8. Aggregation from E25 to E28
R9. Aggregation from E25 to E30
R10. Aggregation from E26 to E3
R11. Assignment from E29 to E4
R12. Assignment from E19 to E15
R13. Assignment from E19 to E20
R14. Association from E21 to E22
R15. Serving from E8 to E5
R16. Serving from E8 to E12
R17. Association from E8 to E9
R18. Assignment from E30 to E15
R19. Assignment from E27 to E8
R20. Assignment from E28 to E5
R21. Assignment from E14 to E11
R22. Assignment from E14 to E13
R23. Assignment from E14 to E16
R24. Aggregation from E14 to E19
R25. Aggregation from E14 to E10
R26. Association from E23 to E24
