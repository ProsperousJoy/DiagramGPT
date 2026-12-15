Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 15 relationships.
Title: O. vs. BP. vs. WP. - SWE.6 Software Qualification Test

Elements:
E1. BusinessProcess "SWE.6.BP1 Develop software qualification test strategy including regression test strategy"
E2. BusinessProcess "SWE.6.BP2 Develop specification for software qualification test"
E3. BusinessProcess "SWE.6.BP3 Select test cases"
E4. BusinessProcess "SWE.6.BP4 Test integrated software"
E5. BusinessProcess "SWE.6.BP5 Establish bidirectional traceability"
E6. BusinessProcess "SWE.6.BP6 Ensure consistency"
E7. BusinessProcess "SWE.6.BP7 Summarize and communicate results"
E8. Outcome "SWE.6.O.1 A software qualification test strategy including regression test strategy consistent with the project plan and release plan is developed to test the integrated software"
E9. Outcome "SWE.6.O.2 A specification for software qualification test of the integrated software according to the software qualification test strategy is developed that is suitable to provide evidence for compliance with the software requirements"
E10. Outcome "SWE.6.O.3 Test cases included in the software qualification test specification are selected according to the software qualification test strategy and the release plan"
E11. Outcome "SWE.6.O.4 The integrated software is tested using the selected test cases and the results of software qualification test are recorded"
E12. Outcome "SWE.6.O.5 Consistency and bidirectional traceability are established between software requirements and software qualification test specification including test cases and between test cases and test results"
E13. Outcome "SWE.6.O.6 Results of the software qualification test are summarized and communicated to all affected parties"
E14. BusinessObject "08-50 Test specification"
E15. BusinessObject "08-52 Test plan"
E16. BusinessObject "13-04 Communication Record"
E17. BusinessObject "13-19 Review Record"
E18. BusinessObject "13-22 Traceability record"
E19. BusinessObject "13-50 Test result"
E20. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and deploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SWE.6 Software Qualification Test Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E21. Label "Overview - SWE.6 Software Qualification Test"
E22. Label "Overview - Process Reference Model"

Relationships:
R1. Realization from E14 to E9
R2. Realization from E14 to E10
R3. Realization from E15 to E8
R4. Realization from E16 to E13
R5. Realization from E17 to E12
R6. Realization from E18 to E12
R7. Realization from E19 to E11
R8. Realization from E19 to E13
R9. Realization from E3 to E10
R10. Realization from E2 to E9
R11. Realization from E5 to E12
R12. Realization from E4 to E11
R13. Realization from E1 to E8
R14. Realization from E6 to E12
R15. Realization from E7 to E13
