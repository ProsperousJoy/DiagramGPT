Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 9 hubungan.
Judul: Overview - SWE.5 Software Integration and Integration Test

Elemen:
E1. Outcome "SWE.5.O.1 A software integration strategy consistent with the project plan, release plan and the software architectural design is developed to integrate the software items"
E2. Outcome "SWE.5.O.2 A software integration test strategy including the regression test strategy is developed to test the software unit and software item interactions"
E3. Outcome "SWE.5.O.3 A specification for software integration test according to the software integration test strategy is developed that is suitable to provide evidence for compliance of the integrated software items with the software architectural design, including the interfaces between the software units and between the software items"
E4. Outcome "SWE.5.O.4 Software units and software items are integrated up to a complete integrated software according to the integration strategy"
E5. Outcome "SWE.5.O.5 Test cases included in the software integration test specification are selected according to the software integration test strategy, and the release plan"
E6. Outcome "SWE.5.O.6 Integrated software items are tested using the selected test cases and the results of software integration test are recorded"
E7. Outcome "SWE.5.O.7 Consistency and bidirectional traceability are established between the elements of the software architectural design and the test cases included in the software integration test specification and between test cases and test results"
E8. Outcome "SWE.5.O.8 Results of the software integration test are summarized and communicated to all affected parties"
E9. BusinessFunction "SWE.5 Software Integration and Integration Test"
E10. BusinessObject "01-03 Software item"
E11. Label "This view describes SWE.5 Software Integration and Integration Test Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E12. BusinessProcess "SWE.5.BP1 Develop software integration strategy" (di dalam E9)
E13. BusinessObject "01-50 Integrated software"
E14. BusinessProcess "SWE.5.BP2 Develop software integration test strategy includingregression test strategy" (di dalam E9)
E15. BusinessObject "08-50 Test specification"
E16. BusinessProcess "SWE.5.BP3 Develop specification for software integration test" (di dalam E9)
E17. BusinessObject "08-52 Test plan"
E18. BusinessProcess "SWE.5.BP4 Integrate software units and software items" (di dalam E9)
E19. BusinessObject "13-04 Communication Record"
E20. BusinessProcess "SWE.5.BP5 Select test cases" (di dalam E9)
E21. Label "O. vs. BP. vs. WP. - SWE.5 Software Integration and Integration Test"
E22. BusinessObject "13-19 Review Record"
E23. BusinessProcess "SWE.5.BP6 Perform software integration test" (di dalam E9)
E24. Label "Overview - Process Reference Model"
E25. BusinessObject "13-22 Traceability record"
E26. BusinessProcess "SWE.5.BP7 Establish bidirectional traceability" (di dalam E9)
E27. BusinessObject "13-50 Test result"
E28. BusinessProcess "SWE.5.BP8 Ensure consistency" (di dalam E9)
E29. BusinessObject "17-02 Build list"
E30. BusinessProcess "SWE.5.BP9 Summarize and communicate results" (di dalam E9)

Hubungan:
R1. Access dengan accessType=Write dari E9 ke E10
R2. Access dengan accessType=Write dari E9 ke E13
R3. Access dengan accessType=Write dari E9 ke E15
R4. Access dengan accessType=Write dari E9 ke E17
R5. Access dengan accessType=Write dari E9 ke E19
R6. Access dengan accessType=Write dari E9 ke E22
R7. Access dengan accessType=Write dari E9 ke E25
R8. Access dengan accessType=Write dari E9 ke E27
R9. Access dengan accessType=Write dari E9 ke E29
