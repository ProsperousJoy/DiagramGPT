Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 26 hubungan.
Judul: Profesionální létání

Elemen:
E1. Grouping "Profesionální využití bezpilotních systémů"
E2. Node "Palubní řídící jednotka" (di dalam E1)
E3. Node "Pozemní řídící jednotka" (di dalam E1)
E4. TechnologyFunction "Příjem FPV obrazu" (di dalam E3)
E5. TechnologyFunction "Zpracování FPV obrazu" (di dalam E2)
E6. Path "Přenos obrazu FPV" (di dalam E1)
E7. TechnologyFunction "Příjem telemetrických údajů" (di dalam E3)
E8. TechnologyFunction "Zpracování telemetrických údajů" (di dalam E2)
E9. TechnologyFunction "Kalibrace" (di dalam E2)
E10. Path "Přenos telemetrie" (di dalam E1)
E11. TechnologyFunction "Vysílání povelů pilota" (di dalam E3)
E12. TechnologyFunction "Autopilot" (di dalam E2)
E13. TechnologyFunction "Příjem povelů pilota" (di dalam E2)
E14. Path "Přenos řídících povelů" (di dalam E1)
E15. TechnologyFunction "Řízení palubního příslušenství" (di dalam E2)
E16. TechnologyFunction "Řízení letových módů" (di dalam E3)
E17. TechnologyFunction "Zpracování řídících povelů" (di dalam E2)
E18. TechnologyFunction "Stabilizace letadla" (di dalam E2)
E19. Path "Přenos řízení palubního příslušenství" (di dalam E1)
E20. TechnologyFunction "Ovládání palubního příslušenství" (di dalam E3)
E21. SystemSoftware "Firmware palubní řídící jednotky" (di dalam E2)
E22. Artifact "Parametry palubního firmware" (di dalam E2)
E23. Artifact "Nastavení bezpilotního systému" (di dalam E3)
E24. SystemSoftware "Firmware pozemní řídící jednotky" (di dalam E3)
E25. Device "Bezpilotní letadlo" (di dalam E1)
E26. Device "Pozemní řídící stanice" (di dalam E1)
E27. Device "Senzory" (di dalam E1)
E28. Device "FPV kamera" (di dalam E1)
E29. Device "FPV zobrazovač" (di dalam E1)
E30. Device "Palubní příslušenství" (di dalam E1)
E31. Device "Řídící stanice palubního příslušenství" (di dalam E1)

Hubungan:
R1. Assignment dari E10 ke E7
R2. Assignment dari E10 ke E8
R3. Assignment dari E6 ke E5
R4. Assignment dari E6 ke E4
R5. Assignment dari E31 ke E20
R6. Aggregation dari E25 ke E2
R7. Aggregation dari E25 ke E27
R8. Aggregation dari E25 ke E28
R9. Aggregation dari E25 ke E30
R10. Aggregation dari E26 ke E3
R11. Assignment dari E29 ke E4
R12. Assignment dari E19 ke E15
R13. Assignment dari E19 ke E20
R14. Association dari E21 ke E22
R15. Serving dari E8 ke E5
R16. Serving dari E8 ke E12
R17. Association dari E8 ke E9
R18. Assignment dari E30 ke E15
R19. Assignment dari E27 ke E8
R20. Assignment dari E28 ke E5
R21. Assignment dari E14 ke E11
R22. Assignment dari E14 ke E13
R23. Assignment dari E14 ke E16
R24. Aggregation dari E14 ke E19
R25. Aggregation dari E14 ke E10
R26. Association dari E23 ke E24
