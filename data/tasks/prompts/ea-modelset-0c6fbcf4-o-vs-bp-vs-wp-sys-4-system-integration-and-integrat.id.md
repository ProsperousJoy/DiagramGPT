Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 19 hubungan.
Judul: O. vs. BP. vs. WP. - SYS.4 System Integration and Integration Test

Elemen:
E1. BusinessProcess "SYS.4.BP1 Develop system integration strategy"
E2. BusinessProcess "SYS.4.BP2 Develop system integration test strategy including regression test strategy"
E3. BusinessProcess "SYS.4.BP3 Develop specification for system integration test"
E4. BusinessProcess "SYS.4.BP4 Integrate system items"
E5. BusinessProcess "SYS.4.BP5 Select test cases"
E6. BusinessProcess "SYS.4.BP6 Perform system integration test"
E7. BusinessProcess "SYS.4.BP7 Establish bidirectional traceability"
E8. BusinessProcess "SYS.4.BP8 Ensure consistency"
E9. BusinessProcess "SYS.4.BP9 Summarize and communicate results"
E10. Outcome "SYS.4.O.1 A system integration strategy consistent with the project plan, therelease plan and the system architectural design is developed tointegrate the system items"
E11. Outcome "SYS.4.O.2 A system integration test strategy including the regression teststrategy is developed to test the system item interactions"
E12. Outcome "SYS.4.O.3 A specification for system integration test according to the system integration test strategy is developed that is suitable to provide evidence for compliance of the integrated system items with the system architectural design, including the interfaces between system items"
E13. Outcome "SYS.4.O.4 System items are integrated up to a complete integrated system according to the integration strategy"
E14. Outcome "SYS.4.O.5 Test cases included in the system integration test specification are selected according to the system integration test strategy and the release plan"
E15. Outcome "SYS.4.O.6 System item interactions are tested using the selected test cases andthe results of system integration testing are recorded"
E16. Outcome "SYS.4.O.7 Consistency and bidirectional traceability between the elements of the system architectural design and test cases included in the system integration test specification and bidirectional traceability between testcases and test results is established"
E17. Outcome "SYS.4.O.8 Results of the system integration test are summarized andcommunicated to all affected parties"
E18. BusinessObject "08-50 Test specification"
E19. BusinessObject "08-52 Test plan"
E20. BusinessObject "11-06 System"
E21. BusinessObject "13-04 Communication Record"
E22. BusinessObject "13-19 Review Record"
E23. BusinessObject "13-22 Traceability record"
E24. BusinessObject "13-50 Test result"
E25. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SYS.4 System Integration and Integration Test Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E26. Label "Overview - SYS.4 System Integration and Integration Test"
E27. Label "Overview - Process Reference Model"

Hubungan:
R1. Realization dari E3 ke E12
R2. Realization dari E2 ke E11
R3. Realization dari E5 ke E14
R4. Realization dari E4 ke E13
R5. Realization dari E1 ke E10
R6. Realization dari E6 ke E15
R7. Realization dari E7 ke E16
R8. Realization dari E8 ke E16
R9. Realization dari E9 ke E17
R10. Realization dari E18 ke E12
R11. Realization dari E18 ke E14
R12. Realization dari E19 ke E10
R13. Realization dari E19 ke E11
R14. Realization dari E20 ke E13
R15. Realization dari E21 ke E17
R16. Realization dari E22 ke E16
R17. Realization dari E23 ke E16
R18. Realization dari E24 ke E15
R19. Realization dari E24 ke E17
