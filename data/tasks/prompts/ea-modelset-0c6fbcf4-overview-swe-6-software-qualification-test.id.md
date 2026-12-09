Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 6 hubungan.
Judul: Overview - SWE.6 Software Qualification Test

Elemen:
E1. Outcome "SWE.6.O.1 A software qualification test strategy including regression test strategy consistent with the project plan and release plan is developed to test the integrated software"
E2. Outcome "SWE.6.O.2 A specification for software qualification test of the integrated software according to the software qualification test strategy is developed that is suitable to provide evidence for compliance with the software requirements"
E3. Outcome "SWE.6.O.3 Test cases included in the software qualification test specification are selected according to the software qualification test strategy and the release plan"
E4. Outcome "SWE.6.O.4 The integrated software is tested using the selected test cases and the results of software qualification test are recorded"
E5. Outcome "SWE.6.O.5 Consistency and bidirectional traceability are established between software requirements and software qualification test specification including test cases and between test cases and test results"
E6. Outcome "SWE.6.O.6 Results of the software qualification test are summarized and communicated to all affected parties"
E7. BusinessFunction "SWE.6 Software Qualification Test"
E8. BusinessObject "08-50 Test specification"
E9. Label "This view describes SWE.6 Software Qualification Test Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E10. BusinessProcess "SWE.6.BP1 Develop software qualification test strategy including regression test strategy" (di dalam E7)
E11. BusinessObject "08-52 Test plan"
E12. BusinessProcess "SWE.6.BP2 Develop specification for software qualification test" (di dalam E7)
E13. BusinessObject "13-04 Communication Record"
E14. BusinessProcess "SWE.6.BP3 Select test cases" (di dalam E7)
E15. BusinessObject "13-19 Review Record"
E16. BusinessProcess "SWE.6.BP4 Test integrated software" (di dalam E7)
E17. BusinessObject "13-22 Traceability record"
E18. BusinessProcess "SWE.6.BP5 Establish bidirectional traceability" (di dalam E7)
E19. Label "O. vs. BP. vs. WP. - SWE.6 Software Qualification Test"
E20. BusinessObject "13-50 Test result"
E21. BusinessProcess "SWE.6.BP6 Ensure consistency" (di dalam E7)
E22. Label "Overview - Process Reference Model"
E23. BusinessProcess "SWE.6.BP7 Summarize and communicate results" (di dalam E7)

Hubungan:
R1. Access dengan accessType=Write dari E7 ke E8
R2. Access dengan accessType=Write dari E7 ke E11
R3. Access dengan accessType=Write dari E7 ke E13
R4. Access dengan accessType=Write dari E7 ke E15
R5. Access dengan accessType=Write dari E7 ke E17
R6. Access dengan accessType=Write dari E7 ke E20
