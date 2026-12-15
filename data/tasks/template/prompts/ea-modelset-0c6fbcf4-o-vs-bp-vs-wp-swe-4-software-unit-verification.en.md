Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 18 relationships.
Title: O. vs. BP. vs. WP. - SWE.4 Software Unit Verification

Elements:
E1. BusinessProcess "SWE.4.BP1 Develop software unit verification strategy including regression strategy"
E2. BusinessProcess "SWE.4.BP2 Develop criteria for unit verification"
E3. BusinessProcess "SWE.4.BP3 Perform static verification of software units"
E4. BusinessProcess "SWE.4.BP4 Test software units"
E5. BusinessProcess "SWE.4.BP5 Establish bidirectional traceability"
E6. BusinessProcess "SWE.4.BP6 Ensure consistency"
E7. BusinessProcess "SWE.4.BP7 Summarize and communicate results"
E8. Outcome "SWE.4.O.1 A software unit verification strategy including regression strategy is developed to verify the software units"
E9. Outcome "SWE.4.O.2 Criteria for software unit verification are developed according to the software unit verification strategy that are suitable to provide evidence for compliance of the software units with the software detailed design and with the non-functional software requirements"
E10. Outcome "SWE.4.O.3 Software units are verified according to the software unit verification strategy and the defined criteria for software unit verification and the results are recorded"
E11. Outcome "SWE.4.O.4 Consistency and bidirectional traceability are established between software units, criteria for verification and verification results"
E12. Outcome "SWE.4.O.5 Results of the unit verification are summarized and communicated toall affected parties"
E13. BusinessObject "08-50 Test specification"
E14. BusinessObject "08-52 Test plan"
E15. BusinessObject "13-04 Communication Record"
E16. BusinessObject "13-19 Review Record"
E17. BusinessObject "13-22 Traceability record"
E18. BusinessObject "13-25 Verification results"
E19. BusinessObject "13-50 Test result"
E20. BusinessObject "15-01 Analysis report"
E21. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and deploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SWE.4 Software Unit Verification Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E22. Label "Overview - SWE.4 Software Unit Verification"
E23. Label "Overview - Process Reference Model"

Relationships:
R1. Realization from E13 to E9
R2. Realization from E14 to E8
R3. Realization from E15 to E12
R4. Realization from E16 to E10
R5. Realization from E16 to E11
R6. Realization from E17 to E11
R7. Realization from E18 to E10
R8. Realization from E18 to E12
R9. Realization from E19 to E10
R10. Realization from E19 to E12
R11. Realization from E20 to E10
R12. Realization from E3 to E10
R13. Realization from E2 to E9
R14. Realization from E5 to E11
R15. Realization from E4 to E10
R16. Realization from E1 to E8
R17. Realization from E6 to E11
R18. Realization from E7 to E12
