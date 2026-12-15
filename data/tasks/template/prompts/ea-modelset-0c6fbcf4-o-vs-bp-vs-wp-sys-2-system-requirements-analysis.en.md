Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 28 relationships.
Title: O. vs. BP. vs. WP. - SYS.2 System Requirements Analysis

Elements:
E1. BusinessProcess "SYS.2.BP1 Specify system requirements"
E2. BusinessProcess "SYS.2.BP2 Structure system requirements"
E3. BusinessProcess "SYS.2.BP3 Analyze system requirements"
E4. BusinessProcess "SYS.2.BP4 Analyze the impact on the operating environment"
E5. BusinessProcess "SYS.2.BP5 Develop verification criteria"
E6. BusinessProcess "SYS.2.BP6 Establish bidirectional traceability"
E7. BusinessProcess "SYS.2.BP7 Ensure consistency"
E8. BusinessProcess "SYS.2.BP8 Communicate agreed system requirements"
E9. Outcome "SYS.2.O.1 A defined set of system requirements is established"
E10. Outcome "SYS.2.O.2 System requirements are categorized and analyzed for correctnessand verifiability"
E11. Outcome "SYS.2.O.3 The impact of system requirements on the operating environment isanalyzed"
E12. Outcome "SYS.2.O.4 Prioritization for implementing the system requirements is defined"
E13. Outcome "SYS.2.O.5 The system requirements are updated as needed"
E14. Outcome "SYS.2.O.6 Consistency and bidirectional traceability are established between stakeholder requirements and system requirements"
E15. Outcome "SYS.2.O.7 The system requirements are evaluated for cost, schedule andtechnical impact"
E16. Outcome "SYS.2.O.8 The system requirements are agreed and communicated to all affectedparties"
E17. BusinessObject "13-04 Communication Record"
E18. BusinessObject "13-19 Review Record"
E19. BusinessObject "13-21 Change control record"
E20. BusinessObject "13-22 Traceability record"
E21. BusinessObject "15-01 Analysis report"
E22. BusinessObject "17-08 Interface requirements specification"
E23. BusinessObject "17-12 System requirements specification"
E24. BusinessObject "17-50 Verification criteria"
E25. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SYS.2 System Requirements Analysis Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E26. Label "Overview - SYS.2 System Requirements Analysis"
E27. Label "Overview - Process Reference Model"

Relationships:
R1. Realization from E17 to E16
R2. Realization from E18 to E14
R3. Realization from E19 to E9
R4. Realization from E20 to E14
R5. Realization from E21 to E10
R6. Realization from E21 to E11
R7. Realization from E21 to E12
R8. Realization from E21 to E15
R9. Realization from E22 to E9
R10. Realization from E22 to E11
R11. Realization from E23 to E9
R12. Realization from E23 to E13
R13. Realization from E24 to E10
R14. Realization from E3 to E9
R15. Realization from E3 to E10
R16. Realization from E3 to E15
R17. Realization from E2 to E10
R18. Realization from E2 to E12
R19. Realization from E5 to E10
R20. Realization from E5 to E15
R21. Realization from E4 to E11
R22. Realization from E4 to E15
R23. Realization from E1 to E9
R24. Realization from E1 to E13
R25. Realization from E1 to E15
R26. Realization from E6 to E14
R27. Realization from E7 to E14
R28. Realization from E8 to E16
