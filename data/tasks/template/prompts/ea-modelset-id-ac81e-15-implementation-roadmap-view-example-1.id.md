Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 35 hubungan.
Judul: 15 Implementation Roadmap View - Example 1

Elemen:
E1. Gap "Cultural Change"
E2. Gap "Operating Model Change"
E3. Gap "Production Service Mgmt Integration"
E4. Plateau "2019/Q1"
E5. Plateau "2019/Q2"
E6. Plateau "2019/Q3"
E7. Plateau "2019/Q4"
E8. WorkPackage "Change Program"
E9. Deliverable "Program Plan"
E10. Deliverable "Roadmap" (di dalam E8)
E11. Deliverable "Agile Training Plan" (di dalam E8)
E12. Deliverable "ArchiMate Training Plan" (di dalam E8)
E13. Deliverable "Tool Integration Plan" (di dalam E8)
E14. WorkPackage "Scrum Training" (di dalam E8)
E15. WorkPackage "Tool Selections" (di dalam E8)
E16. ImplementationEvent "Program Approved"
E17. WorkPackage "Program Planning" (di dalam E8)
E18. WorkPackage "ArchiMate 3 Training" (di dalam E8)
E19. WorkPackage "Operating Model Change" (di dalam E8)
E20. WorkPackage "Demand Mgmt Team Establishment" (di dalam E8)
E21. WorkPackage "Demand Mgmt Practicing" (di dalam E8)
E22. WorkPackage "Agile Development Integration" (di dalam E8)
E23. WorkPackage "Service Mgmt Integration" (di dalam E8)
E24. ImplementationEvent "Program Completed"
E25. WorkPackage "EA Function Re-Organization" (di dalam E8)

Hubungan:
R1. Association dari E1 ke E4
R2. Association dari E1 ke E5
R3. Association dari E2 ke E5
R4. Association dari E2 ke E6
R5. Association dari E3 ke E7
R6. Association dari E3 ke E6
R7. Triggering dari E4 ke E5
R8. Triggering dari E5 ke E6
R9. Triggering dari E6 ke E7
R10. Realization dari E22 ke E7
R11. Triggering dari E22 ke E23
R12. Triggering dari E25 ke E21
R13. Triggering dari E25 ke E15
R14. Realization dari E21 ke E6
R15. Triggering dari E21 ke E22
R16. Realization dari E12 ke E5
R17. Realization dari E13 ke E6
R18. Realization dari E23 ke E7
R19. Triggering dari E23 ke E24
R20. Realization dari E15 ke E13
R21. Access dengan accessType=Read dari E17 ke E9
R22. Realization dari E17 ke E10
R23. Triggering dari E17 ke E19
R24. Realization dari E14 ke E11
R25. Triggering dari E19 ke E14
R26. Triggering dari E19 ke E18
R27. Triggering dari E19 ke E20
R28. Triggering dari E19 ke E25
R29. Realization dari E11 ke E5
R30. Triggering dari E20 ke E15
R31. Triggering dari E20 ke E21
R32. Realization dari E18 ke E12
R33. Realization dari E10 ke E4
R34. Access dengan accessType=Write dari E16 ke E9
R35. Triggering dari E16 ke E17
