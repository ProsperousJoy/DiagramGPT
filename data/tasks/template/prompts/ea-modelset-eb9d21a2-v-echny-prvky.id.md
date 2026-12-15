Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 45 elemen dan 44 hubungan.
Judul: Všechny prvky

Elemen:
E1. Device "Bzučák"
E2. Device "Vypínač"
E3. Grouping "Nevyužité prvky"
E4. Device "I2C Splitter" (di dalam E3)
E5. Device "Mini OSD" (di dalam E3)
E6. Device "PPM Encoder" (di dalam E3)
E7. Device "Pixhawk 2.4.8"
E8. Device "Přijímač FrSky"
E9. Device "Letové rádio telemetrie"
E10. Device "Pozemní rádio telemetrie"
E11. Device "PC"
E12. Node "Palubní řídící jednotka"
E13. Node "Pozemní řídící jednotka"
E14. TechnologyFunction "Příjem FPV obrazu" (di dalam E13)
E15. TechnologyFunction "Zpracování FPV obrazu" (di dalam E12)
E16. Path "Přenos obrazu FPV"
E17. TechnologyFunction "Příjem telemetrických údajů" (di dalam E13)
E18. TechnologyFunction "Zpracování telemetrických údajů" (di dalam E12)
E19. TechnologyFunction "Kalibrace" (di dalam E12)
E20. Path "Přenos telemetrie"
E21. TechnologyFunction "Vysílání povelů pilota" (di dalam E13)
E22. TechnologyFunction "Autopilot" (di dalam E12)
E23. TechnologyFunction "Příjem povelů pilota" (di dalam E12)
E24. Path "Přenos řídících povelů"
E25. TechnologyFunction "Zpracování řídících povelů" (di dalam E12)
E26. TechnologyFunction "Stabilizace letadla" (di dalam E12)
E27. TechnologyFunction "Řízení letových módů" (di dalam E13)
E28. TechnologyFunction "Řízení palubního příslušenství" (di dalam E12)
E29. Path "Přenos řízení palubního příslušenství"
E30. TechnologyFunction "Ovládání palubního příslušenství" (di dalam E13)
E31. SystemSoftware "Firmware palubní řídící jednotky" (di dalam E12)
E32. Artifact "Parametry palubního firmware" (di dalam E12)
E33. Artifact "Nastavení bezpilotního systému" (di dalam E13)
E34. SystemSoftware "Firmware pozemní řídící jednotky" (di dalam E13)
E35. Device "Bezpilotní letadlo"
E36. Device "Kvadrokoptéra ZD550"
E37. Device "GPS Modul"
E38. Device "Vysílač FrSky"
E39. Device "Pozemní řídící stanice"
E40. Device "Senzory"
E41. Device "FPV kamera"
E42. Device "Napájecí modul"
E43. Device "FPV zobrazovač"
E44. Device "Palubní příslušenství"
E45. Device "Řídící stanice palubního příslušenství"

Hubungan:
R1. Assignment dari E20 ke E17
R2. Assignment dari E20 ke E18
R3. Assignment dari E16 ke E14
R4. Assignment dari E16 ke E15
R5. Assignment dari E45 ke E30
R6. Aggregation dari E35 ke E41
R7. Aggregation dari E35 ke E40
R8. Aggregation dari E35 ke E12
R9. Aggregation dari E35 ke E44
R10. Aggregation dari E39 ke E13
R11. Assignment dari E43 ke E14
R12. Assignment dari E29 ke E30
R13. Assignment dari E29 ke E28
R14. Association dari E31 ke E32
R15. Association dari E18 ke E19
R16. Serving dari E18 ke E15
R17. Serving dari E18 ke E22
R18. Serving dari E18 ke E9
R19. Assignment dari E44 ke E28
R20. Assignment dari E40 ke E18
R21. Assignment dari E41 ke E15
R22. Aggregation dari E24 ke E29
R23. Assignment dari E24 ke E27
R24. Assignment dari E24 ke E23
R25. Assignment dari E24 ke E21
R26. Aggregation dari E24 ke E20
R27. Association dari E33 ke E34
R28. Specialization dari E36 ke E35
R29. Specialization dari E7 ke E12
R30. Specialization dari E37 ke E40
R31. Serving dari E37 ke E22
R32. Specialization dari E42 ke E40
R33. Assignment dari E9 ke E7
R34. Serving dari E9 ke E24
R35. Assignment dari E10 ke E11
R36. Serving dari E10 ke E24 "sekundární řízení"
R37. Serving dari E10 ke E13
R38. Serving dari E8 ke E24
R39. Assignment dari E8 ke E7
R40. Serving dari E38 ke E24 "primární řízení"
R41. Specialization dari E38 ke E39
R42. Specialization dari E11 ke E39
R43. Assignment dari E1 ke E7
R44. Assignment dari E2 ke E7
