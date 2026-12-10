Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 48 relationships.
Title: Základní prvky

Elements:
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
E11. TechnologyFunction "Příjem FPV obrazu" (inside E10)
E12. TechnologyFunction "Zpracování FPV obrazu" (inside E9)
E13. Path "Přenos obrazu FPV"
E14. Device "PPM Encoder"
E15. TechnologyFunction "Příjem telemetrických údajů" (inside E10)
E16. TechnologyFunction "Zpracování telemetrických údajů" (inside E9)
E17. TechnologyFunction "Kalibrace" (inside E9)
E18. Path "Přenos telemetrie"
E19. TechnologyFunction "Vysílání povelů pilota" (inside E10)
E20. TechnologyFunction "Autopilot" (inside E9)
E21. TechnologyFunction "Příjem povelů pilota" (inside E9)
E22. Path "Přenos řídících povelů"
E23. TechnologyFunction "Zpracování řídících povelů" (inside E9)
E24. TechnologyFunction "Stabilizace letadla" (inside E9)
E25. TechnologyFunction "Řízení letových módů" (inside E10)
E26. TechnologyFunction "Řízení palubního příslušenství" (inside E9)
E27. Path "Přenos řízení palubního příslušenství"
E28. TechnologyFunction "Ovládání palubního příslušenství" (inside E10)
E29. SystemSoftware "Firmware palubní řídící jednotky" (inside E9)
E30. Artifact "Parametry palubního firmware" (inside E9)
E31. Artifact "Nastavení bezpilotního systému" (inside E10)
E32. SystemSoftware "Firmware pozemní řídící jednotky" (inside E10)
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

Relationships:
R1. Assignment from E18 to E15
R2. Assignment from E18 to E16
R3. Assignment from E13 to E11
R4. Assignment from E13 to E12
R5. Assignment from E42 to E28
R6. Aggregation from E33 to E38
R7. Aggregation from E33 to E37
R8. Aggregation from E33 to E9
R9. Aggregation from E33 to E41
R10. Aggregation from E36 to E10
R11. Assignment from E40 to E11
R12. Assignment from E27 to E28
R13. Assignment from E27 to E26
R14. Association from E29 to E30
R15. Association from E16 to E17
R16. Serving from E16 to E12
R17. Serving from E16 to E20
R18. Serving from E16 to E5
R19. Serving from E16 to E6
R20. Assignment from E41 to E26
R21. Assignment from E37 to E16
R22. Assignment from E38 to E12
R23. Aggregation from E22 to E27
R24. Assignment from E22 to E25
R25. Assignment from E22 to E21
R26. Assignment from E22 to E19
R27. Aggregation from E22 to E18
R28. Aggregation from E10 to E7
R29. Association from E31 to E32
R30. Specialization from E34 to E33
R31. Specialization from E4 to E9
R32. Specialization from E35 to E37
R33. Serving from E35 to E20
R34. Assignment from E35 to E4
R35. Specialization from E39 to E37
R36. Assignment from E39 to E4
R37. Assignment from E6 to E4
R38. Serving from E6 to E22
R39. Serving from E7 to E22 "sekundární řízení"
R40. Assignment from E7 to E8
R41. Serving from E5 to E12
R42. Assignment from E5 to E4
R43. Assignment from E14 to E4
R44. Serving from E14 to E23
R45. Assignment from E1 to E4
R46. Assignment from E2 to E4
R47. Assignment from E3 to E4
R48. Specialization from E8 to E36
