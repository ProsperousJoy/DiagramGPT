Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 18 hubungan.
Judul: Sportovní létání

Elemen:
E1. Grouping "Sportovní využití bezpilotních systémů"
E2. Node "Pozemní řídící jednotka" (di dalam E1)
E3. Node "Palubní řídící jednotka" (di dalam E1)
E4. TechnologyFunction "Příjem FPV obrazu" (di dalam E2)
E5. TechnologyFunction "Zpracování FPV obrazu" (di dalam E3)
E6. Path "Přenos obrazu FPV" (di dalam E1)
E7. TechnologyFunction "Příjem telemetrických údajů" (di dalam E2)
E8. TechnologyFunction "Zpracování telemetrických údajů" (di dalam E3)
E9. Path "Přenos telemetrie" (di dalam E1)
E10. TechnologyFunction "Vysílání povelů pilota" (di dalam E2)
E11. TechnologyFunction "Kalibrace" (di dalam E3)
E12. TechnologyFunction "Příjem povelů pilota" (di dalam E3)
E13. Path "Přenos řídících povelů" (di dalam E1)
E14. Artifact "Nastavení bezpilotního systému" (di dalam E2)
E15. TechnologyFunction "Zpracování řídících povelů" (di dalam E3)
E16. TechnologyFunction "Stabilizace letadla" (di dalam E3)
E17. SystemSoftware "Firmware pozemní řídící jednotky" (di dalam E2)
E18. SystemSoftware "Firmware palubní řídící jednotky" (di dalam E3)
E19. Artifact "Parametry palubního firmware" (di dalam E3)
E20. Device "Bezpilotní letadlo" (di dalam E1)
E21. Device "Pozemní řídící stanice" (di dalam E1)
E22. Device "Senzory" (di dalam E1)
E23. Device "FPV kamera" (di dalam E1)
E24. Device "FPV zobrazovač" (di dalam E1)

Hubungan:
R1. Assignment dari E9 ke E7
R2. Assignment dari E9 ke E8
R3. Aggregation dari E21 ke E2
R4. Assignment dari E23 ke E5
R5. Assignment dari E13 ke E10
R6. Assignment dari E13 ke E12
R7. Aggregation dari E13 ke E9
R8. Assignment dari E6 ke E5
R9. Assignment dari E6 ke E4
R10. Aggregation dari E20 ke E3
R11. Aggregation dari E20 ke E22
R12. Aggregation dari E20 ke E23
R13. Association dari E14 ke E17
R14. Assignment dari E24 ke E4
R15. Association dari E18 ke E19
R16. Serving dari E8 ke E5
R17. Association dari E8 ke E11
R18. Assignment dari E22 ke E8
