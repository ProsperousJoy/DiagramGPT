Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 21 relationships.
Title: Gap analysis and roadmaps

Elements:
E1. Gap "Gap Baseline - Transition architecture"
E2. Gap "Gap transition architecture - Target architecture"
E3. Plateau "Baseline 2013"
E4. Plateau "Transition architecture2014"
E5. Plateau "Target architecture 2015"
E6. Node "Application server"
E7. ApplicationComponent "CRM system"
E8. BusinessProcess "Register order"
E9. BusinessProcess "Process customer order"
E10. ApplicationInterface "Customer risk interface"
E11. Deliverable "Deployed CRM application"
E12. Deliverable "Deployed hardware"
E13. Deliverable "Revised business processes"
E14. Deliverable "Redeveloped application interfaces"
E15. WorkPackage "Project CRM system"

Relationships:
R1. Association from E3 to E1
R2. Triggering from E3 to E4
R3. Triggering from E4 to E5
R4. Association from E4 to E2
R5. Aggregation from E4 to E8
R6. Aggregation from E5 to E6
R7. Aggregation from E5 to E8
R8. Aggregation from E5 to E10
R9. Aggregation from E5 to E9
R10. Aggregation from E5 to E7
R11. Realization from E15 to E14
R12. Realization from E15 to E12
R13. Realization from E15 to E11
R14. Realization from E15 to E13
R15. Realization from E11 to E7
R16. Realization from E14 to E10
R17. Association from E1 to E4
R18. Association from E2 to E5
R19. Realization from E12 to E6
R20. Realization from E13 to E9
R21. Realization from E13 to E8
