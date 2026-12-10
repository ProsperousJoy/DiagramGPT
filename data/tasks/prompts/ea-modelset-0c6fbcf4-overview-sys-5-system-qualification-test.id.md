Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 6 hubungan.
Judul: Overview - SYS.5 System Qualification Test

Elemen:
E1. Outcome "SYS.5.O.1 A system qualification test strategy including regression test strategy consistent with the project plan and release plan is developed to test the integrated system"
E2. Outcome "SYS.5.O.2 A specification for system qualification test of the integrated system according to the system qualification test strategy is developed that issuitable to provide evidence for compliance with the system requirements"
E3. Outcome "SYS.5.O.3 Test cases included in the system qualification test specification are selected according to the system qualification test strategy and the release plan"
E4. Outcome "SYS.5.O.4 The integrated system is tested using the selected test cases and the results of system qualification test are recorded"
E5. Outcome "SYS.5.O.5 Consistency and bidirectional traceability are established between system requirements and test cases included in the system qualification test specification and between test cases and test results"
E6. Outcome "SYS.5.O.6 results of the system qualification test are summarized and communicated to all affected parties"
E7. BusinessFunction "SYS.5 System Qualification Test"
E8. BusinessObject "08-50 Test specification"
E9. Label "This view describes SYS.5 System Qualification Test Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E10. BusinessProcess "SYS.5.BP1 Develop system qualification test strategy including regression test strategy" (di dalam E7)
E11. BusinessObject "08-52 Test plan"
E12. BusinessProcess "SYS.5.BP2 Develop specification for system qualification test" (di dalam E7)
E13. BusinessObject "13-04 Communication Record"
E14. BusinessProcess "SYS.5.BP3 Select test cases" (di dalam E7)
E15. BusinessObject "13-19 Review Record"
E16. BusinessProcess "SYS.5.BP4 Test integrated system" (di dalam E7)
E17. BusinessObject "13-22 Traceability record"
E18. BusinessProcess "SYS.5.BP5 Establish bidirectional traceability" (di dalam E7)
E19. Label "O. vs. BP. vs. WP. - SYS.5 System Qualification Test"
E20. BusinessObject "13-50 Test result"
E21. BusinessProcess "SYS.5.BP6 Ensure consistency" (di dalam E7)
E22. Label "Overview - Process Reference Model"
E23. BusinessProcess "SYS.5.BP7 Summarize and communicate results" (di dalam E7)

Hubungan:
R1. Access dengan accessType=Write dari E7 ke E8
R2. Access dengan accessType=Write dari E7 ke E11
R3. Access dengan accessType=Write dari E7 ke E13
R4. Access dengan accessType=Write dari E7 ke E15
R5. Access dengan accessType=Write dari E7 ke E17
R6. Access dengan accessType=Write dari E7 ke E20
