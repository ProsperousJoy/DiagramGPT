Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 18 relationships.
Title: 16 Implementation Roadmap View - Example 2

Elements:
E1. Gap "Gap 1"
E2. Gap "Gap 2"
E3. Plateau "As-Is Architecture"
E4. Plateau "Transition Architecture 1"
E5. Plateau "Transition Architecture 2"
E6. Plateau "Transition Architecture 3"
E7. Plateau "To-Be Architecture"
E8. Grouping "Group of Application Service 1"
E9. Grouping "Group of Application Service 2"
E10. Requirement "Requirement"
E11. ApplicationService "Application Service 1" (inside E8)
E12. ApplicationService "Application Service 2" (inside E8)
E13. ApplicationService "Application Service 5" (inside E9)
E14. ApplicationService "Application Service 3" (inside E8)
E15. ApplicationService "Application Service 4" (inside E8)
E16. ApplicationService "Application Service 6" (inside E9)
E17. ApplicationComponent "Application Component 1"
E18. Deliverable "Deliverable 1"
E19. Deliverable "Deliverable 2"
E20. Deliverable "Deliverable 3"
E21. WorkPackage "Program A"
E22. WorkPackage "Project 1" (inside E21)
E23. WorkPackage "Project 2" (inside E21)
E24. WorkPackage "Project 3" (inside E21)

Relationships:
R1. Association from E1 to E4
R2. Association from E1 to E5
R3. Association from E2 to E5
R4. Association from E2 to E6
R5. Triggering from E3 to E4
R6. Triggering from E4 to E5
R7. Aggregation from E4 to E8
R8. Triggering from E5 to E6
R9. Aggregation from E5 to E9
R10. Triggering from E6 to E7
R11. Aggregation from E6 to E10
R12. Realization from E17 to E10
R13. Realization from E18 to E8
R14. Realization from E19 to E9
R15. Realization from E20 to E17
R16. Realization from E22 to E18
R17. Realization from E24 to E20
R18. Realization from E23 to E19
