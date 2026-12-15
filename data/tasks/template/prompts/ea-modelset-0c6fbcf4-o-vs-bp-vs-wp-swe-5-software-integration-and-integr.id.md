Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 22 hubungan.
Judul: O. vs. BP. vs. WP. - SWE.5 Software Integration and Integration Test

Elemen:
E1. BusinessProcess "SWE.5.BP1 Develop software integration strategy"
E2. BusinessProcess "SWE.5.BP2 Develop software integration test strategy includingregression test strategy"
E3. BusinessProcess "SWE.5.BP3 Develop specification for software integration test"
E4. BusinessProcess "SWE.5.BP4 Integrate software units and software items"
E5. BusinessProcess "SWE.5.BP5 Select test cases"
E6. BusinessProcess "SWE.5.BP6 Perform software integration test"
E7. BusinessProcess "SWE.5.BP7 Establish bidirectional traceability"
E8. BusinessProcess "SWE.5.BP8 Ensure consistency"
E9. BusinessProcess "SWE.5.BP9 Summarize and communicate results"
E10. Outcome "SWE.5.O.1 A software integration strategy consistent with the project plan, release plan and the software architectural design is developed to integrate the software items"
E11. Outcome "SWE.5.O.2 A software integration test strategy including the regression test strategy is developed to test the software unit and software item interactions"
E12. Outcome "SWE.5.O.3 A specification for software integration test according to the software integration test strategy is developed that is suitable to provide evidence for compliance of the integrated software items with the software architectural design, including the interfaces between the software units and between the software items"
E13. Outcome "SWE.5.O.4 Software units and software items are integrated up to a complete integrated software according to the integration strategy"
E14. Outcome "SWE.5.O.5 Test cases included in the software integration test specification are selected according to the software integration test strategy, and the release plan"
E15. Outcome "SWE.5.O.6 Integrated software items are tested using the selected test cases and the results of software integration test are recorded"
E16. Outcome "SWE.5.O.7 Consistency and bidirectional traceability are established between the elements of the software architectural design and the test cases included in the software integration test specification and between test cases and test results"
E17. Outcome "SWE.5.O.8 Results of the software integration test are summarized and communicated to all affected parties"
E18. BusinessObject "01-03 Software item"
E19. BusinessObject "01-50 Integrated software"
E20. BusinessObject "08-50 Test specification"
E21. BusinessObject "08-52 Test plan"
E22. BusinessObject "13-04 Communication Record"
E23. BusinessObject "13-19 Review Record"
E24. BusinessObject "13-22 Traceability record"
E25. BusinessObject "13-50 Test result"
E26. BusinessObject "17-02 Build list"
E27. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and deploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SWE.5 Software Integration and Integration Test Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E28. Label "Overview - SWE.5 Software Integration and Integration Test"
E29. Label "Overview - Process Reference Model"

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
R10. Realization dari E18 ke E13
R11. Realization dari E19 ke E13
R12. Realization dari E20 ke E12
R13. Realization dari E20 ke E14
R14. Realization dari E21 ke E10
R15. Realization dari E21 ke E11
R16. Realization dari E22 ke E17
R17. Realization dari E23 ke E16
R18. Realization dari E24 ke E16
R19. Realization dari E25 ke E15
R20. Realization dari E25 ke E17
R21. Realization dari E26 ke E13
R22. Realization dari E26 ke E16
