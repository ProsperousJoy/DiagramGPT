Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 21 relationships.
Title: BIAN MetaModel

Elements:
E1. Label (no label)
E2. Label "2021-05-08"
E3. Grouping "Business Area"
E4. Capability "Business Capability"
E5. Capability "Business Domain"
E6. BusinessObject "Analytics Object"
E7. BusinessInteraction "Functional Pattern"
E8. BusinessFunction "Action Term"
E9. Capability "Service Domain"
E10. BusinessObject "Generic Artifact"
E11. BusinessObject "Behavior Qualifier Type"
E12. BusinessObject "Asset Type"
E13. BusinessObject "Control Record"
E14. BusinessObject "Behavior Qualifier"
E15. BusinessService "Service Group"
E16. Requirement "Condition"
E17. BusinessService "Service Operation"
E18. BusinessObject "Message"

Relationships:
R1. Composition from E3 to E5
R2. Composition from E5 to E5
R3. Composition from E5 to E9
R4. Serving from E9 to E4
R5. Realization from E6 to E9
R6. Composition from E4 to E4
R7. Realization from E7 to E9
R8. Access with accessType=ReadWrite from E7 to E10
R9. Aggregation from E7 to E8
R10. Aggregation from E10 to E11
R11. Aggregation from E10 to E13
R12. Realization from E8 to E17
R13. Aggregation from E11 to E14
R14. Aggregation from E13 to E14
R15. Realization from E13 to E9
R16. Realization from E15 to E9
R17. Composition from E15 to E17
R18. Realization from E12 to E9
R19. Access with accessType=Write from E17 to E18 "output message"
R20. Access with accessType=Read from E17 to E18 "input message"
R21. Realization from E17 to E16 "precondition / post condition"
