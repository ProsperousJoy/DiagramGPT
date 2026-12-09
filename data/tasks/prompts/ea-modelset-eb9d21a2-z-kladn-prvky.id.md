Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 48 hubungan.
Judul: Základní prvky

Elemen:
E1. Device "Bzučák"
E2. Device "Vypínač"
E3. Device "I2C Splitter"
E4. Device "Pixhawk 2.4.8"
E5. Device "Mini OSD"
E6. Device "Letové rádio telemetrie"
E7. Device "Pozemní rádio telemetrie"
E8. Device "PC"
E9. Node "Palubní řídící jednotka"
E10. Node "Pozemní řídící jednotka"
E11. TechnologyFunction "Příjem FPV obrazu" (di dalam E10)
E12. TechnologyFunction "Zpracování FPV obrazu" (di dalam E9)
E13. Path "Přenos obrazu FPV"
E14. Device "PPM Encoder"
E15. TechnologyFunction "Příjem telemetrických údajů" (di dalam E10)
E16. TechnologyFunction "Zpracování telemetrických údajů" (di dalam E9)
E17. TechnologyFunction "Kalibrace" (di dalam E9)
E18. Path "Přenos telemetrie"
E19. TechnologyFunction "Vysílání povelů pilota" (di dalam E10)
E20. TechnologyFunction "Autopilot" (di dalam E9)
E21. TechnologyFunction "Příjem povelů pilota" (di dalam E9)
E22. Path "Přenos řídících povelů"
E23. TechnologyFunction "Zpracování řídících povelů" (di dalam E9)
E24. TechnologyFunction "Stabilizace letadla" (di dalam E9)
E25. TechnologyFunction "Řízení letových módů" (di dalam E10)
E26. TechnologyFunction "Řízení palubního příslušenství" (di dalam E9)
E27. Path "Přenos řízení palubního příslušenství"
E28. TechnologyFunction "Ovládání palubního příslušenství" (di dalam E10)
E29. SystemSoftware "Firmware palubní řídící jednotky" (di dalam E9)
E30. Artifact "Parametry palubního firmware" (di dalam E9)
E31. Artifact "Nastavení bezpilotního systému" (di dalam E10)
E32. SystemSoftware "Firmware pozemní řídící jednotky" (di dalam E10)
E33. Device "Bezpilotní letadlo"
E34. Device "Kvadrokoptéra ZD550"
E35. Device "GPS Modul"
E36. Device "Pozemní řídící stanice"
E37. Device "Senzory"
E38. Device "FPV kamera"
E39. Device "Napájecí modul"
E40. Device "FPV zobrazovač"
E41. Device "Palubní příslušenství"
E42. Device "Řídící stanice palubního příslušenství"

Hubungan:
R1. Assignment dari E18 ke E15
R2. Assignment dari E18 ke E16
R3. Assignment dari E13 ke E11
R4. Assignment dari E13 ke E12
R5. Assignment dari E42 ke E28
R6. Aggregation dari E33 ke E38
R7. Aggregation dari E33 ke E37
R8. Aggregation dari E33 ke E9
R9. Aggregation dari E33 ke E41
R10. Aggregation dari E36 ke E10
R11. Assignment dari E40 ke E11
R12. Assignment dari E27 ke E28
R13. Assignment dari E27 ke E26
R14. Association dari E29 ke E30
R15. Association dari E16 ke E17
R16. Serving dari E16 ke E12
R17. Serving dari E16 ke E20
R18. Serving dari E16 ke E5
R19. Serving dari E16 ke E6
R20. Assignment dari E41 ke E26
R21. Assignment dari E37 ke E16
R22. Assignment dari E38 ke E12
R23. Aggregation dari E22 ke E27
R24. Assignment dari E22 ke E25
R25. Assignment dari E22 ke E21
R26. Assignment dari E22 ke E19
R27. Aggregation dari E22 ke E18
R28. Aggregation dari E10 ke E7
R29. Association dari E31 ke E32
R30. Specialization dari E34 ke E33
R31. Specialization dari E4 ke E9
R32. Specialization dari E35 ke E37
R33. Serving dari E35 ke E20
R34. Assignment dari E35 ke E4
R35. Specialization dari E39 ke E37
R36. Assignment dari E39 ke E4
R37. Assignment dari E6 ke E4
R38. Serving dari E6 ke E22
R39. Serving dari E7 ke E22 "sekundární řízení"
R40. Assignment dari E7 ke E8
R41. Serving dari E5 ke E12
R42. Assignment dari E5 ke E4
R43. Assignment dari E14 ke E4
R44. Serving dari E14 ke E23
R45. Assignment dari E1 ke E4
R46. Assignment dari E2 ke E4
R47. Assignment dari E3 ke E4
R48. Specialization dari E8 ke E36
