Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 15 hubungan.
Judul: O. vs. BP. vs. WP. - SYS.5 System Qualification Test

Elemen:
E1. BusinessProcess "SYS.5.BP1 Develop system qualification test strategy including regression test strategy"
E2. BusinessProcess "SYS.5.BP2 Develop specification for system qualification test"
E3. BusinessProcess "SYS.5.BP3 Select test cases"
E4. BusinessProcess "SYS.5.BP4 Test integrated system"
E5. BusinessProcess "SYS.5.BP5 Establish bidirectional traceability"
E6. BusinessProcess "SYS.5.BP6 Ensure consistency"
E7. BusinessProcess "SYS.5.BP7 Summarize and communicate results"
E8. Outcome "SYS.5.O.1 A system qualification test strategy including regression test strategy consistent with the project plan and release plan is developed to test the integrated system"
E9. Outcome "SYS.5.O.2 A specification for system qualification test of the integrated system according to the system qualification test strategy is developed that issuitable to provide evidence for compliance with the system requirements"
E10. Outcome "SYS.5.O.3 Test cases included in the system qualification test specification are selected according to the system qualification test strategy and the release plan"
E11. Outcome "SYS.5.O.4 The integrated system is tested using the selected test cases and the results of system qualification test are recorded"
E12. Outcome "SYS.5.O.5 Consistency and bidirectional traceability are established between system requirements and test cases included in the system qualification test specification and between test cases and test results"
E13. Outcome "SYS.5.O.6 results of the system qualification test are summarized and communicated to all affected parties"
E14. BusinessObject "08-50 Test specification"
E15. BusinessObject "08-52 Test plan"
E16. BusinessObject "13-04 Communication Record"
E17. BusinessObject "13-19 Review Record"
E18. BusinessObject "13-22 Traceability record"
E19. BusinessObject "13-50 Test result"
E20. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SYS.5 System Qualification Test Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E21. Label "Overview - SYS.5 System Qualification Test"
E22. Label "Overview - Process Reference Model"

Hubungan:
R1. Realization dari E3 ke E10
R2. Realization dari E2 ke E9
R3. Realization dari E5 ke E12
R4. Realization dari E4 ke E11
R5. Realization dari E1 ke E8
R6. Realization dari E6 ke E12
R7. Realization dari E7 ke E13
R8. Realization dari E14 ke E9
R9. Realization dari E14 ke E10
R10. Realization dari E15 ke E8
R11. Realization dari E16 ke E13
R12. Realization dari E17 ke E12
R13. Realization dari E18 ke E12
R14. Realization dari E19 ke E11
R15. Realization dari E19 ke E13
