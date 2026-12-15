Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 22 relationships.
Title: Enterprise Security Model with Architecture & IT Security

Elements:
E1. Label "Enterprise Security Model with Architecture & IT Security interfaces"
E2. BusinessFunction "Activities from EA domains including ESA"
E3. Stakeholder "Stakeholder"
E4. Driver "Driver"
E5. Goal "Goal"
E6. Constraint "Constraint"
E7. Assessment "Security Analysis & Ranking"
E8. Outcome "Solution Recommended"
E9. Requirement "Business Requirements"
E10. Capability "Capability"
E11. Capability "Solution Capability" (inside E10)
E12. Capability "Security Capability" (inside E10)
E13. Capability "Other Capability" (inside E10)
E14. BusinessFunction "Activities from IT Security (SA&A process)"
E15. Assessment "Statement of Sensitivity"
E16. Requirement "IT Security Requirement"
E17. ImplementationEvent "Implemented Security Control"
E18. Resource "Asset"
E19. Grouping "Recommended Security Control (SA&A process)"
E20. TechnologyService "Technical Security Control" (inside E19)
E21. TechnologyService "Operational Security Control" (inside E19)
E22. BusinessService "Management Security Controls" (inside E19)
E23. Value "Asset Value"
E24. Assessment "Vulnerability"
E25. Assessment "IT Security Risk"
E26. BusinessActor "Threat Agent"
E27. Assessment "Threat"

Relationships:
R1. Association with isDirected=true from E26 to E27 "pose"
R2. Influence from E24 to E25
R3. Influence from E23 to E25
R4. Association with isDirected=true from E27 to E24 "exploit"
R5. Influence from E27 to E25
R6. Influence from E19 to E25
R7. Realization from E19 to E12 "Implement and test"
R8. Realization from E19 to E16 "realize"
R9. Influence from E17 to E16
R10. Association from E4 to E5
R11. Realization from E9 to E8
R12. Association from E6 to E9
R13. Influence from E6 to E5
R14. Association with isDirected=true from E18 to E23 "has"
R15. Assignment from E18 to E10
R16. Association with isDirected=true from E18 to E24 "has"
R17. Realization from E10 to E9
R18. Specialization from E16 to E9
R19. Association from E3 to E4
R20. Realization from E8 to E5
R21. Influence from E15 to E9
R22. Influence from E7 to E8
