Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 35 relationships.
Title: 15 Implementation Roadmap View - Example 1

Elements:
E1. Gap "Cultural Change"
E2. Gap "Operating Model Change"
E3. Gap "Production Service Mgmt Integration"
E4. Plateau "2019/Q1"
E5. Plateau "2019/Q2"
E6. Plateau "2019/Q3"
E7. Plateau "2019/Q4"
E8. WorkPackage "Change Program"
E9. Deliverable "Program Plan"
E10. Deliverable "Roadmap" (inside E8)
E11. Deliverable "Agile Training Plan" (inside E8)
E12. Deliverable "ArchiMate Training Plan" (inside E8)
E13. Deliverable "Tool Integration Plan" (inside E8)
E14. WorkPackage "Scrum Training" (inside E8)
E15. WorkPackage "Tool Selections" (inside E8)
E16. ImplementationEvent "Program Approved"
E17. WorkPackage "Program Planning" (inside E8)
E18. WorkPackage "ArchiMate 3 Training" (inside E8)
E19. WorkPackage "Operating Model Change" (inside E8)
E20. WorkPackage "Demand Mgmt Team Establishment" (inside E8)
E21. WorkPackage "Demand Mgmt Practicing" (inside E8)
E22. WorkPackage "Agile Development Integration" (inside E8)
E23. WorkPackage "Service Mgmt Integration" (inside E8)
E24. ImplementationEvent "Program Completed"
E25. WorkPackage "EA Function Re-Organization" (inside E8)

Relationships:
R1. Association from E1 to E4
R2. Association from E1 to E5
R3. Association from E2 to E5
R4. Association from E2 to E6
R5. Association from E3 to E7
R6. Association from E3 to E6
R7. Triggering from E4 to E5
R8. Triggering from E5 to E6
R9. Triggering from E6 to E7
R10. Realization from E22 to E7
R11. Triggering from E22 to E23
R12. Triggering from E25 to E21
R13. Triggering from E25 to E15
R14. Realization from E21 to E6
R15. Triggering from E21 to E22
R16. Realization from E12 to E5
R17. Realization from E13 to E6
R18. Realization from E23 to E7
R19. Triggering from E23 to E24
R20. Realization from E15 to E13
R21. Access with accessType=Read from E17 to E9
R22. Realization from E17 to E10
R23. Triggering from E17 to E19
R24. Realization from E14 to E11
R25. Triggering from E19 to E14
R26. Triggering from E19 to E18
R27. Triggering from E19 to E20
R28. Triggering from E19 to E25
R29. Realization from E11 to E5
R30. Triggering from E20 to E15
R31. Triggering from E20 to E21
R32. Realization from E18 to E12
R33. Realization from E10 to E4
R34. Access with accessType=Write from E16 to E9
R35. Triggering from E16 to E17
