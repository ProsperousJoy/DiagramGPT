Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 7 relationships.
Title: Overview - HWE.1 Hardware Requirements Analysis

Elements:
E1. Outcome "HWE.1.O.1 The hardware requirements to be allocated to the hardware elements ofthe system and their interfaces are defined"
E2. Outcome "HWE.1.O.2 Hardware requirements are categorized and analysed"
E3. Outcome "HWE.1.O.3 The impact of hardware requirements on the operating environment is analysed"
E4. Outcome "HWE.1.O.4 Prioritization of hardware requirements is defined"
E5. Outcome "HWE.1.O.5 The hardware requirements are updated as needed"
E6. Outcome "HWE.1.O.6 Consistency and bidirectional traceability are established between system requirements and hardware requirements. Consistency and bidirectional traceability are established between system architectural design and hardware requirements"
E7. Outcome "HWE.1.O.7 The hardware requirements are evaluated for cost, schedule andtechnical impact"
E8. Outcome "HWE.1.O.8 The hardware requirements are agreed and communicated to all affected parties"
E9. Label "This view describes HWE.1 Hardware Requirements Analysis Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is PRM/PAM Hardware Engineering (HWE) (https://www.intacs.info/images/uploads/intacs_HW_Engineering_PRM_PAM_v1.0.pdf)"
E10. BusinessFunction "HWE.1 Hardware Requirements Analysis"
E11. BusinessObject "13-04 Communication Record"
E12. BusinessProcess "HWE.1.BP1 Specify hardware requirements" (inside E10)
E13. BusinessObject "13-19 Review Record"
E14. BusinessProcess "HWE.1.BP2 Structure hardware requirements" (inside E10)
E15. BusinessObject "13-21 Change control record"
E16. BusinessProcess "HWE.1.BP3 Analyse hardware requirements" (inside E10)
E17. BusinessObject "13-22 Traceability record"
E18. BusinessProcess "HWE.1.BP4 Analyse the impact on the operating environment" (inside E10)
E19. BusinessObject "15-01 Analysis report"
E20. BusinessProcess "HWE.1.BP5 Establish bidirectional traceability" (inside E10)
E21. BusinessObject "17-08 Interface requirements specification"
E22. BusinessProcess "HWE.1.BP6 Ensure consistency" (inside E10)
E23. BusinessObject "17-HW01 Hardware requirements specification"
E24. BusinessProcess "HWE.1.BP7 Communicate agreed hardware requirements" (inside E10)

Relationships:
R1. Access with accessType=Write from E10 to E15
R2. Access with accessType=Write from E10 to E17
R3. Access with accessType=Write from E10 to E21
R4. Access with accessType=Write from E10 to E13
R5. Access with accessType=Write from E10 to E19
R6. Access with accessType=Write from E10 to E23
R7. Access with accessType=Write from E10 to E11
