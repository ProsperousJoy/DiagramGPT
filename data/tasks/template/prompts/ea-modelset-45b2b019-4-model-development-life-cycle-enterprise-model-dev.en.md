Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 28 relationships.
Title: 4. Model Development Life Cycle (Enterprise model development)

Elements:
E1. Grouping "Delivery Train"
E2. BusinessProcess "Epic Backlog" (inside E1)
E3. BusinessProcess "Epic Backlog" (inside E1)
E4. BusinessProcess "Agile Development" (inside E1)
E5. BusinessProcess "User Acceptance Testing" (inside E1)
E6. BusinessProcess "Production Deployment" (inside E1)
E7. Grouping "Data Architecture"
E8. BusinessProcess "Data Modelling" (inside E7)
E9. BusinessProcess "Model Deployment"
E10. BusinessProcess "Iterative Data Architecture" (inside E7)
E11. BusinessFunction "Enrich/harvest Conceptual Model"
E12. BusinessFunction "Transform Conceptual to Enterprise Logical"
E13. BusinessFunction "Enhance Logical Model"
E14. BusinessFunction "Transform to Enterprise Physical"
E15. BusinessFunction "Promote to UAT Physical"
E16. BusinessFunction "Promote to Production"
E17. Grouping "Model LC"
E18. Grouping "Enterprise" (inside E17)
E19. Grouping "PreProduction" (inside E17)
E20. Grouping "Production" (inside E17)
E21. DataObject "Pre-Production Enterprise Physical Model" (inside E19)
E22. DataObject "Production Enterprise Physical Model" (inside E20)
E23. DataObject "Conceptual Model" (inside E18)
E24. DataObject "Enterprise Logical Model" (inside E18)
E25. DataObject "Enterprise Physical Model(s)" (inside E18)

Relationships:
R1. Association from E8 to E13
R2. Association from E8 to E14
R3. Triggering from E8 to E4 "flow"
R4. Serving from E8 to E10
R5. Association from E10 to E11
R6. Association from E10 to E12
R7. Triggering from E10 to E8
R8. Triggering from E4 to E8 "rework"
R9. Serving from E4 to E5
R10. Triggering from E5 to E6 "flow"
R11. Triggering from E5 to E9
R12. Triggering from E6 to E9 "trigger"
R13. Serving from E3 to E8
R14. Serving from E3 to E4
R15. Triggering from E2 to E10
R16. Serving from E2 to E3
R17. Access with accessType=ReadWrite from E11 to E23
R18. Access with accessType=Read from E12 to E23
R19. Access with accessType=Write from E12 to E24
R20. Access with accessType=ReadWrite from E13 to E24
R21. Access with accessType=Read from E14 to E24
R22. Access with accessType=Write from E14 to E25
R23. Access with accessType=Write from E15 to E21
R24. Access with accessType=Read from E15 to E25
R25. Access with accessType=Read from E16 to E21
R26. Access with accessType=Write from E16 to E22
R27. Composition from E9 to E15 "part of"
R28. Composition from E9 to E16 "part of"
