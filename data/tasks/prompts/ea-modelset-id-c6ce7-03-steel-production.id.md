Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 34 hubungan.
Judul: 03 Steel Production

Elemen:
E1. TechnologyProcess "Processing Raw Materials"
E2. TechnologyProcess "Steel Making"
E3. TechnologyProcess "Transportation"
E4. Grouping "Raw Factories"
E5. Material "Cokes"
E6. Material "Coal"
E7. Facility "Blast Fumace"
E8. Facility "Cokes Factory" (di dalam E4)
E9. DistributionNetwork "Rail Transport"
E10. DistributionNetwork "Conveyor Belts"
E11. Material "Pellets"
E12. Facility "Pellet Factory" (di dalam E4)
E13. Material "Iron Ore"
E14. Material "Sinters"
E15. Facility "Sinter Factory" (di dalam E4)
E16. TechnologyProcess "Storage"
E17. TechnologyProcess "Casting"
E18. TechnologyProcess "Rolling"
E19. Product "Steel Product"
E20. Material "Liquid Iron"
E21. Contract "Steel Contract" (di dalam E19)
E22. Material "Scrap"
E23. Facility "Warehouse"
E24. Facility "Steel Plant"
E25. Material "Steel Slabs"
E26. Facility "Hot Strip Mill"
E27. Material "Finished Steel" (di dalam E19)
E28. Material "Oxygen"

Hubungan:
R1. Triggering dari E17 ke E18
R2. Triggering dari E1 ke E2
R3. Triggering dari E18 ke E16
R4. Triggering dari E2 ke E17
R5. Association dari E6 ke E10
R6. Association dari E13 ke E10
R7. Access dengan accessType=Write dari E7 ke E5
R8. Access dengan accessType=Write dari E7 ke E11
R9. Access dengan accessType=Write dari E7 ke E14
R10. Assignment dari E7 ke E2
R11. Association dari E7 ke E9
R12. Access dengan accessType=Write dari E7 ke E20
R13. Assignment dari E4 ke E1
R14. Access dengan accessType=Write dari E8 ke E6
R15. Access dengan accessType=Write dari E8 ke E5
R16. Association dari E8 ke E9
R17. Access dengan accessType=Write dari E15 ke E13
R18. Access dengan accessType=Write dari E15 ke E14
R19. Access dengan accessType=Write dari E12 ke E13
R20. Access dengan accessType=Write dari E12 ke E11
R21. Assignment dari E9 ke E3
R22. Access dengan accessType=Write dari E24 ke E20
R23. Access dengan accessType=Write dari E24 ke E22
R24. Access dengan accessType=Write dari E24 ke E28
R25. Assignment dari E24 ke E17
R26. Access dengan accessType=Write dari E24 ke E25
R27. Association dari E24 ke E9
R28. Access dengan accessType=Write dari E26 ke E25
R29. Assignment dari E26 ke E18
R30. Access dengan accessType=Write dari E26 ke E27
R31. Association dari E26 ke E9
R32. Access dengan accessType=Write dari E23 ke E27
R33. Assignment dari E23 ke E16
R34. Association dari E23 ke E9
