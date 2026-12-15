Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 28 relationships.
Title: O. vs. BP. vs. WP. - SWE.1 Software Requirements Analysis

Elements:
E1. BusinessProcess "SWE.1.BP1 Specify software requirements"
E2. BusinessProcess "SWE.1.BP2 Structure software requirements"
E3. BusinessProcess "SWE.1.BP3 Analyze software requirements"
E4. BusinessProcess "SWE.1.BP4 Analyze the impact on the operating environment"
E5. BusinessProcess "SWE.1.BP5 Develop verification criteria"
E6. BusinessProcess "SWE.1.BP6 Establish bidirectional traceability"
E7. BusinessProcess "SWE.1.BP7 Ensure consistency"
E8. BusinessProcess "SWE.1.BP8 Communicate agreed software requirements"
E9. Outcome "SWE.1.O.1 The software requirements to be allocated to the software elements ofthe system and their interfaces are defined"
E10. Outcome "SWE.1.O.2 Software requirements are categorized and analyzed for correctness and verifiability"
E11. Outcome "SWE.1.O.3 The impact of software requirements on the operating environment is analyzed"
E12. Outcome "SWE.1.O.4 Prioritization for implementing the software requirements is defined"
E13. Outcome "SWE.1.O.5 The software requirements are updated as needed"
E14. Outcome "SWE.1.O.6 Consistency and bidirectional traceability are established between system requirements and software requirements; and consistency and bidirectional traceability are established between system architectural design and software requirements"
E15. Outcome "SWE.1.O.7 The software requirements are evaluated for cost, schedule andtechnical impact"
E16. Outcome "SWE.1.O.8 The software requirements are agreed and communicated to allaffected parties"
E17. BusinessObject "11-04 Product release package"
E18. BusinessObject "13-19 Review Record"
E19. BusinessObject "13-21 Change control record"
E20. BusinessObject "13-22 Traceability record"
E21. BusinessObject "15-01 Analysis report"
E22. BusinessObject "17-08 Interface requirements specification"
E23. BusinessObject "17-11 Software requirements specification"
E24. BusinessObject "17-50 Verification criteria"
E25. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SWE.1 Software Requirements Analysis Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E26. Label "Overview - SWE.1 Software Requirements Analysis"
E27. Label "Overview - Process Reference Model"

Relationships:
R1. Realization from E3 to E10
R2. Realization from E3 to E15
R3. Realization from E2 to E10
R4. Realization from E2 to E12
R5. Realization from E5 to E10
R6. Realization from E5 to E15
R7. Realization from E4 to E11
R8. Realization from E4 to E15
R9. Realization from E1 to E9
R10. Realization from E1 to E13
R11. Realization from E1 to E15
R12. Realization from E6 to E14
R13. Realization from E7 to E14
R14. Realization from E8 to E16
R15. Realization from E17 to E16
R16. Realization from E18 to E14
R17. Realization from E19 to E13
R18. Realization from E19 to E15
R19. Realization from E20 to E9
R20. Realization from E20 to E14
R21. Realization from E21 to E10
R22. Realization from E21 to E11
R23. Realization from E21 to E12
R24. Realization from E21 to E15
R25. Realization from E22 to E9
R26. Realization from E22 to E11
R27. Realization from E23 to E9
R28. Realization from E24 to E10
