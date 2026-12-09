Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 7 hubungan.
Judul: Overview - SYS.4 System Integration and Integration Test

Elemen:
E1. Outcome "SYS.4.O.1 A system integration strategy consistent with the project plan, therelease plan and the system architectural design is developed tointegrate the system items"
E2. Outcome "SYS.4.O.2 A system integration test strategy including the regression teststrategy is developed to test the system item interactions"
E3. Outcome "SYS.4.O.3 A specification for system integration test according to the system integration test strategy is developed that is suitable to provide evidence for compliance of the integrated system items with the system architectural design, including the interfaces between system items"
E4. Outcome "SYS.4.O.4 System items are integrated up to a complete integrated system according to the integration strategy"
E5. Outcome "SYS.4.O.5 Test cases included in the system integration test specification are selected according to the system integration test strategy and the release plan"
E6. Outcome "SYS.4.O.6 System item interactions are tested using the selected test cases andthe results of system integration testing are recorded"
E7. Outcome "SYS.4.O.7 Consistency and bidirectional traceability between the elements of the system architectural design and test cases included in the system integration test specification and bidirectional traceability between testcases and test results is established"
E8. Outcome "SYS.4.O.8 Results of the system integration test are summarized andcommunicated to all affected parties"
E9. BusinessFunction "SYS.4 System Integration and Integration Test"
E10. BusinessObject "08-50 Test specification"
E11. Label "This view describes SYS.4 System Integration and Integration Test Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E12. BusinessProcess "SYS.4.BP1 Develop system integration strategy" (di dalam E9)
E13. BusinessObject "08-52 Test plan"
E14. BusinessProcess "SYS.4.BP2 Develop system integration test strategy including regression test strategy" (di dalam E9)
E15. BusinessObject "11-06 System"
E16. BusinessProcess "SYS.4.BP3 Develop specification for system integration test" (di dalam E9)
E17. BusinessObject "13-04 Communication Record"
E18. BusinessProcess "SYS.4.BP4 Integrate system items" (di dalam E9)
E19. BusinessObject "13-19 Review Record"
E20. BusinessProcess "SYS.4.BP5 Select test cases" (di dalam E9)
E21. Label "O. vs. BP. vs. WP. - SYS.4 System Integration and Integration Test"
E22. BusinessObject "13-22 Traceability record"
E23. BusinessProcess "SYS.4.BP6 Perform system integration test" (di dalam E9)
E24. Label "Overview - Process Reference Model"
E25. BusinessObject "13-50 Test result"
E26. BusinessProcess "SYS.4.BP7 Establish bidirectional traceability" (di dalam E9)
E27. BusinessProcess "SYS.4.BP8 Ensure consistency" (di dalam E9)
E28. BusinessProcess "SYS.4.BP9 Summarize and communicate results" (di dalam E9)

Hubungan:
R1. Access dengan accessType=Write dari E9 ke E10
R2. Access dengan accessType=Write dari E9 ke E13
R3. Access dengan accessType=Write dari E9 ke E15
R4. Access dengan accessType=Write dari E9 ke E17
R5. Access dengan accessType=Write dari E9 ke E19
R6. Access dengan accessType=Write dari E9 ke E22
R7. Access dengan accessType=Write dari E9 ke E25
