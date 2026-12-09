Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 8 hubungan.
Judul: Overview - SWE.4 Software Unit Verification

Elemen:
E1. Outcome "SWE.4.O.1 A software unit verification strategy including regression strategy is developed to verify the software units"
E2. Outcome "SWE.4.O.2 Criteria for software unit verification are developed according to the software unit verification strategy that are suitable to provide evidence for compliance of the software units with the software detailed design and with the non-functional software requirements"
E3. Outcome "SWE.4.O.3 Software units are verified according to the software unit verification strategy and the defined criteria for software unit verification and the results are recorded"
E4. Outcome "SWE.4.O.4 Consistency and bidirectional traceability are established between software units, criteria for verification and verification results"
E5. Outcome "SWE.4.O.5 Results of the unit verification are summarized and communicated toall affected parties"
E6. BusinessFunction "SWE.4 Software Unit Verification"
E7. BusinessObject "08-50 Test specification"
E8. Label "This view describes SWE.4 Software Unit Verification Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E9. BusinessProcess "SWE.4.BP1 Develop software unit verification strategy including regression strategy" (di dalam E6)
E10. BusinessObject "08-52 Test plan"
E11. BusinessProcess "SWE.4.BP2 Develop criteria for unit verification" (di dalam E6)
E12. BusinessObject "13-04 Communication Record"
E13. BusinessProcess "SWE.4.BP3 Perform static verification of software units" (di dalam E6)
E14. BusinessObject "13-19 Review Record"
E15. BusinessProcess "SWE.4.BP4 Test software units" (di dalam E6)
E16. BusinessObject "13-22 Traceability record"
E17. BusinessProcess "SWE.4.BP5 Establish bidirectional traceability" (di dalam E6)
E18. Label "O. vs. BP. vs. WP. - SWE.4 Software Unit Verification"
E19. BusinessObject "13-25 Verification results"
E20. BusinessProcess "SWE.4.BP6 Ensure consistency" (di dalam E6)
E21. Label "Overview - Process Reference Model"
E22. BusinessObject "13-50 Test result"
E23. BusinessProcess "SWE.4.BP7 Summarize and communicate results" (di dalam E6)
E24. BusinessObject "15-01 Analysis report"

Hubungan:
R1. Access dengan accessType=Write dari E6 ke E7
R2. Access dengan accessType=Write dari E6 ke E10
R3. Access dengan accessType=Write dari E6 ke E12
R4. Access dengan accessType=Write dari E6 ke E14
R5. Access dengan accessType=Write dari E6 ke E16
R6. Access dengan accessType=Write dari E6 ke E19
R7. Access dengan accessType=Write dari E6 ke E22
R8. Access dengan accessType=Write dari E6 ke E24
