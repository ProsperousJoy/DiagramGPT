Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 35 hubungan.
Judul: Steel production factory

Elemen:
E1. TechnologyProcess "Processing raw materials"
E2. TechnologyProcess "Steel making"
E3. TechnologyProcess "Transportation"
E4. Grouping (tanpa label)
E5. Facility "Cokes factory" (di dalam E4)
E6. Facility "Blast furnace"
E7. Material "Coal"
E8. Material "Cokes"
E9. DistributionNetwork "Rail transport"
E10. Facility "Pellet factory" (di dalam E4)
E11. DistributionNetwork "Conveyor belts"
E12. Material "Pellets"
E13. Facility "Sinter factory" (di dalam E4)
E14. Material "Iron ore"
E15. Material "Sinters"
E16. TechnologyProcess "Casting"
E17. TechnologyProcess "Rolling"
E18. TechnologyProcess "Storage"
E19. Product "Steel product"
E20. Material "Liquid iron"
E21. Contract "Steel contract" (di dalam E19)
E22. Facility "Steel plant"
E23. Facility "Hot strip mill"
E24. Facility "Warehouse"
E25. Material "Scrap"
E26. Material "Steel slabs"
E27. Material "Finished steel" (di dalam E19)
E28. Equipment "Converter" (di dalam E22)
E29. Node "Roll line" (di dalam E23)
E30. Material "Oxygen"
E31. Equipment "Roll" (di dalam E29)
E32. SystemSoftware "Process control software" (di dalam E29)

Hubungan:
R1. Access dengan accessType=Read dari E22 ke E20
R2. Access dengan accessType=Read dari E22 ke E25
R3. Access dengan accessType=Read dari E22 ke E30
R4. Access dengan accessType=Write dari E22 ke E26
R5. Assignment dari E22 ke E16
R6. Access dengan accessType=Read dari E23 ke E26
R7. Access dengan accessType=Write dari E23 ke E27
R8. Assignment dari E23 ke E17
R9. Flow dari E32 ke E31
R10. Access dengan accessType=Read dari E6 ke E8
R11. Access dengan accessType=Read dari E6 ke E12
R12. Access dengan accessType=Read dari E6 ke E15
R13. Access dengan accessType=Write dari E6 ke E20
R14. Assignment dari E6 ke E2
R15. Triggering dari E2 ke E16
R16. Triggering dari E17 ke E18
R17. Triggering dari E1 ke E2
R18. Triggering dari E16 ke E17
R19. Assignment dari E4 ke E1
R20. Access dengan accessType=Read dari E13 ke E14
R21. Access dengan accessType=Write dari E13 ke E15
R22. Access dengan accessType=Write dari E10 ke E12
R23. Access dengan accessType=Read dari E10 ke E14
R24. Access dengan accessType=Read dari E5 ke E7
R25. Access dengan accessType=Write dari E5 ke E8
R26. Association dari E11 ke E7
R27. Association dari E11 ke E14
R28. Association dari E9 ke E6
R29. Association dari E9 ke E5
R30. Association dari E9 ke E22
R31. Association dari E9 ke E23
R32. Association dari E9 ke E24
R33. Assignment dari E9 ke E3
R34. Access dengan accessType=Read dari E24 ke E27
R35. Assignment dari E24 ke E18
