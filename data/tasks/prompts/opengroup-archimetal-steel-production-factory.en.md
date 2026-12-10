Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 35 relationships.
Title: Steel production factory

Elements:
E1. TechnologyProcess "Processing raw materials"
E2. TechnologyProcess "Steel making"
E3. TechnologyProcess "Transportation"
E4. Grouping (no label)
E5. Facility "Cokes factory" (inside E4)
E6. Facility "Blast furnace"
E7. Material "Coal"
E8. Material "Cokes"
E9. DistributionNetwork "Rail transport"
E10. Facility "Pellet factory" (inside E4)
E11. DistributionNetwork "Conveyor belts"
E12. Material "Pellets"
E13. Facility "Sinter factory" (inside E4)
E14. Material "Iron ore"
E15. Material "Sinters"
E16. TechnologyProcess "Casting"
E17. TechnologyProcess "Rolling"
E18. TechnologyProcess "Storage"
E19. Product "Steel product"
E20. Material "Liquid iron"
E21. Contract "Steel contract" (inside E19)
E22. Facility "Steel plant"
E23. Facility "Hot strip mill"
E24. Facility "Warehouse"
E25. Material "Scrap"
E26. Material "Steel slabs"
E27. Material "Finished steel" (inside E19)
E28. Equipment "Converter" (inside E22)
E29. Node "Roll line" (inside E23)
E30. Material "Oxygen"
E31. Equipment "Roll" (inside E29)
E32. SystemSoftware "Process control software" (inside E29)

Relationships:
R1. Access with accessType=Read from E22 to E20
R2. Access with accessType=Read from E22 to E25
R3. Access with accessType=Read from E22 to E30
R4. Access with accessType=Write from E22 to E26
R5. Assignment from E22 to E16
R6. Access with accessType=Read from E23 to E26
R7. Access with accessType=Write from E23 to E27
R8. Assignment from E23 to E17
R9. Flow from E32 to E31
R10. Access with accessType=Read from E6 to E8
R11. Access with accessType=Read from E6 to E12
R12. Access with accessType=Read from E6 to E15
R13. Access with accessType=Write from E6 to E20
R14. Assignment from E6 to E2
R15. Triggering from E2 to E16
R16. Triggering from E17 to E18
R17. Triggering from E1 to E2
R18. Triggering from E16 to E17
R19. Assignment from E4 to E1
R20. Access with accessType=Read from E13 to E14
R21. Access with accessType=Write from E13 to E15
R22. Access with accessType=Write from E10 to E12
R23. Access with accessType=Read from E10 to E14
R24. Access with accessType=Read from E5 to E7
R25. Access with accessType=Write from E5 to E8
R26. Association from E11 to E7
R27. Association from E11 to E14
R28. Association from E9 to E6
R29. Association from E9 to E5
R30. Association from E9 to E22
R31. Association from E9 to E23
R32. Association from E9 to E24
R33. Assignment from E9 to E3
R34. Access with accessType=Read from E24 to E27
R35. Assignment from E24 to E18
