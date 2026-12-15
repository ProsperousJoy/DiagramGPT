Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 4 hubungan.
Judul: Rekreační létání

Elemen:
E1. Grouping "Rekreační využití bezpilotních systémů"
E2. Node "Palubní řídící jednotka" (di dalam E1)
E3. Node "Pozemní řídící jednotka" (di dalam E1)
E4. Path "Přenos řídících povelů" (di dalam E1)
E5. TechnologyFunction "Příjem povelů pilota" (di dalam E2)
E6. TechnologyFunction "Vysílání povelů pilota" (di dalam E3)
E7. TechnologyFunction "Zpracování řídících povelů" (di dalam E2)
E8. TechnologyFunction "Stabilizace letadla" (di dalam E2)
E9. SystemSoftware "Firmware pozemní řídící jednotky" (di dalam E3)
E10. SystemSoftware "Firmware palubní řídící jednotky" (di dalam E2)
E11. Device "Bezpilotní letadlo" (di dalam E1)
E12. Device "Pozemní řídící stanice" (di dalam E1)

Hubungan:
R1. Assignment dari E4 ke E6
R2. Assignment dari E4 ke E5
R3. Aggregation dari E12 ke E3
R4. Aggregation dari E11 ke E2
