Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 34 relationships.
Title: 03 Steel Production

Elements:
E1. TechnologyProcess "Processing Raw Materials"
E2. TechnologyProcess "Steel Making"
E3. TechnologyProcess "Transportation"
E4. Grouping "Raw Factories"
E5. Material "Cokes"
E6. Material "Coal"
E7. Facility "Blast Fumace"
E8. Facility "Cokes Factory" (inside E4)
E9. DistributionNetwork "Rail Transport"
E10. DistributionNetwork "Conveyor Belts"
E11. Material "Pellets"
E12. Facility "Pellet Factory" (inside E4)
E13. Material "Iron Ore"
E14. Material "Sinters"
E15. Facility "Sinter Factory" (inside E4)
E16. TechnologyProcess "Storage"
E17. TechnologyProcess "Casting"
E18. TechnologyProcess "Rolling"
E19. Product "Steel Product"
E20. Material "Liquid Iron"
E21. Contract "Steel Contract" (inside E19)
E22. Material "Scrap"
E23. Facility "Warehouse"
E24. Facility "Steel Plant"
E25. Material "Steel Slabs"
E26. Facility "Hot Strip Mill"
E27. Material "Finished Steel" (inside E19)
E28. Material "Oxygen"

Relationships:
R1. Triggering from E17 to E18
R2. Triggering from E1 to E2
R3. Triggering from E18 to E16
R4. Triggering from E2 to E17
R5. Association from E6 to E10
R6. Association from E13 to E10
R7. Access with accessType=Write from E7 to E5
R8. Access with accessType=Write from E7 to E11
R9. Access with accessType=Write from E7 to E14
R10. Assignment from E7 to E2
R11. Association from E7 to E9
R12. Access with accessType=Write from E7 to E20
R13. Assignment from E4 to E1
R14. Access with accessType=Write from E8 to E6
R15. Access with accessType=Write from E8 to E5
R16. Association from E8 to E9
R17. Access with accessType=Write from E15 to E13
R18. Access with accessType=Write from E15 to E14
R19. Access with accessType=Write from E12 to E13
R20. Access with accessType=Write from E12 to E11
R21. Assignment from E9 to E3
R22. Access with accessType=Write from E24 to E20
R23. Access with accessType=Write from E24 to E22
R24. Access with accessType=Write from E24 to E28
R25. Assignment from E24 to E17
R26. Access with accessType=Write from E24 to E25
R27. Association from E24 to E9
R28. Access with accessType=Write from E26 to E25
R29. Assignment from E26 to E18
R30. Access with accessType=Write from E26 to E27
R31. Association from E26 to E9
R32. Access with accessType=Write from E23 to E27
R33. Assignment from E23 to E16
R34. Association from E23 to E9
