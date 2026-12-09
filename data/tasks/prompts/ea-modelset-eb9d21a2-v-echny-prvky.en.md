Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 45 elements and 44 relationships.
Title: Všechny prvky

Elements:
E1. Device "Bzučák"
E2. Device "Vypínač"
E3. Grouping "Nevyužité prvky"
E4. Device "I2C Splitter" (inside E3)
E5. Device "Mini OSD" (inside E3)
E6. Device "PPM Encoder" (inside E3)
E7. Device "Pixhawk 2.4.8"
E8. Device "Přijímač FrSky"
E9. Device "Letové rádio telemetrie"
E10. Device "Pozemní rádio telemetrie"
E11. Device "PC"
E12. Node "Palubní řídící jednotka"
E13. Node "Pozemní řídící jednotka"
E14. TechnologyFunction "Příjem FPV obrazu" (inside E13)
E15. TechnologyFunction "Zpracování FPV obrazu" (inside E12)
E16. Path "Přenos obrazu FPV"
E17. TechnologyFunction "Příjem telemetrických údajů" (inside E13)
E18. TechnologyFunction "Zpracování telemetrických údajů" (inside E12)
E19. TechnologyFunction "Kalibrace" (inside E12)
E20. Path "Přenos telemetrie"
E21. TechnologyFunction "Vysílání povelů pilota" (inside E13)
E22. TechnologyFunction "Autopilot" (inside E12)
E23. TechnologyFunction "Příjem povelů pilota" (inside E12)
E24. Path "Přenos řídících povelů"
E25. TechnologyFunction "Zpracování řídících povelů" (inside E12)
E26. TechnologyFunction "Stabilizace letadla" (inside E12)
E27. TechnologyFunction "Řízení letových módů" (inside E13)
E28. TechnologyFunction "Řízení palubního příslušenství" (inside E12)
E29. Path "Přenos řízení palubního příslušenství"
E30. TechnologyFunction "Ovládání palubního příslušenství" (inside E13)
E31. SystemSoftware "Firmware palubní řídící jednotky" (inside E12)
E32. Artifact "Parametry palubního firmware" (inside E12)
E33. Artifact "Nastavení bezpilotního systému" (inside E13)
E34. SystemSoftware "Firmware pozemní řídící jednotky" (inside E13)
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

Relationships:
R1. Assignment from E20 to E17
R2. Assignment from E20 to E18
R3. Assignment from E16 to E14
R4. Assignment from E16 to E15
R5. Assignment from E45 to E30
R6. Aggregation from E35 to E41
R7. Aggregation from E35 to E40
R8. Aggregation from E35 to E12
R9. Aggregation from E35 to E44
R10. Aggregation from E39 to E13
R11. Assignment from E43 to E14
R12. Assignment from E29 to E30
R13. Assignment from E29 to E28
R14. Association from E31 to E32
R15. Association from E18 to E19
R16. Serving from E18 to E15
R17. Serving from E18 to E22
R18. Serving from E18 to E9
R19. Assignment from E44 to E28
R20. Assignment from E40 to E18
R21. Assignment from E41 to E15
R22. Aggregation from E24 to E29
R23. Assignment from E24 to E27
R24. Assignment from E24 to E23
R25. Assignment from E24 to E21
R26. Aggregation from E24 to E20
R27. Association from E33 to E34
R28. Specialization from E36 to E35
R29. Specialization from E7 to E12
R30. Specialization from E37 to E40
R31. Serving from E37 to E22
R32. Specialization from E42 to E40
R33. Assignment from E9 to E7
R34. Serving from E9 to E24
R35. Assignment from E10 to E11
R36. Serving from E10 to E24 "sekundární řízení"
R37. Serving from E10 to E13
R38. Serving from E8 to E24
R39. Assignment from E8 to E7
R40. Serving from E38 to E24 "primární řízení"
R41. Specialization from E38 to E39
R42. Specialization from E11 to E39
R43. Assignment from E1 to E7
R44. Assignment from E2 to E7
