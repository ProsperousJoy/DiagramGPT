Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 32 relationships.
Title: 4. Model Development Life Cycle

Elements:
E1. Grouping "Delivery Train"
E2. BusinessProcess "Epic Backlog" (inside E1)
E3. BusinessProcess "Sprint Scoping" (inside E1)
E4. BusinessProcess "Agile Development" (inside E1)
E5. BusinessProcess "QA" (inside E1)
E6. BusinessProcess "User Acceptance Testing" (inside E1)
E7. BusinessProcess "Production Deployment" (inside E1)
E8. AndJunction "Junction" (inside E1)
E9. Grouping "Data Architecture"
E10. BusinessProcess "Iterative Data Architecture" (inside E9)
E11. BusinessProcess "Data Modelling" (inside E9)
E12. BusinessProcess "Model Deployment"
E13. Label "Short term fine grain" (inside E9)
E14. Label "Long term coarse grain" (inside E9)
E15. BusinessFunction "Enrich/harvest Conceptual Model"
E16. BusinessFunction "Transform Conceptual to Enterprise Logical"
E17. BusinessFunction "Enhance Logical Model"
E18. BusinessFunction "Transform to Enterprise Physical"
E19. BusinessFunction "Promote to UAT Physical"
E20. BusinessFunction "Promote to Production"
E21. Grouping "Model LC"
E22. Grouping "Enterprise" (inside E21)
E23. Grouping "PreProduction" (inside E21)
E24. Grouping "Production" (inside E21)
E25. DataObject "Pre-Production Enterprise Physical Model" (inside E23)
E26. DataObject "Production Enterprise Physical Model" (inside E24)
E27. DataObject "Conceptual Model" (inside E22)
E28. DataObject "Enterprise Logical Model" (inside E22)
E29. DataObject "Enterprise Physical Model(s)" (inside E22)

Relationships:
R1. Association from E11 to E17
R2. Association from E11 to E18
R3. Serving from E11 to E10
R4. Triggering from E11 to E4 "flow"
R5. Association from E10 to E15
R6. Triggering from E10 to E11
R7. Association from E10 to E16
R8. Serving from E10 to E10
R9. Triggering from E4 to E5 "flow"
R10. Triggering from E4 to E11 "rework"
R11. Triggering from E5 to E3 "next cycle"
R12. Triggering from E5 to E6
R13. Serving from E5 to E4 "rework"
R14. Triggering from E6 to E7 "flow"
R15. Triggering from E6 to E12
R16. Triggering from E6 to E8
R17. Triggering from E7 to E12 "trigger"
R18. Triggering from E2 to E3
R19. Serving from E2 to E10
R20. Triggering from E3 to E11
R21. Access with accessType=ReadWrite from E15 to E27
R22. Access with accessType=Read from E16 to E27
R23. Access with accessType=Write from E16 to E28
R24. Access with accessType=ReadWrite from E17 to E28
R25. Access with accessType=Read from E18 to E28
R26. Access with accessType=Write from E18 to E29
R27. Access with accessType=Write from E19 to E25
R28. Access with accessType=Read from E19 to E29
R29. Access with accessType=Read from E20 to E25
R30. Access with accessType=Write from E20 to E26
R31. Composition from E12 to E19 "part of"
R32. Composition from E12 to E20 "part of"
