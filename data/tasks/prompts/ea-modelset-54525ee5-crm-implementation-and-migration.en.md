Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 22 relationships.
Title: CRM implementation and migration

Elements:
E1. Plateau "Current state"
E2. Plateau "Transition state"
E3. Plateau "Target state"
E4. BusinessProcess "Process customer order"
E5. BusinessProcess "Approve customer data"
E6. BusinessService "Customer approval service"
E7. ApplicationComponent "CRM system"
E8. BusinessProcess "Track customer order"
E9. BusinessService "Order information service"
E10. ApplicationComponent "Customer order monitoring application"
E11. Deliverable "Redesigned business processes"
E12. Deliverable "Deployed CRM application"
E13. Deliverable "Redesigned business processes"
E14. Deliverable "Deployed Customer order monitoring application"
E15. WorkPackage "CRM project"
E16. WorkPackage "Customer order monitoring project"
E17. WorkPackage "CRM transformation program"

Relationships:
R1. Realization from E16 to E13
R2. Realization from E16 to E14
R3. Realization from E15 to E11
R4. Realization from E15 to E12
R5. Triggering from E1 to E2
R6. Aggregation from E2 to E7
R7. Aggregation from E2 to E5
R8. Aggregation from E2 to E4
R9. Triggering from E2 to E3
R10. Aggregation from E2 to E6
R11. Aggregation from E3 to E10
R12. Aggregation from E3 to E8
R13. Aggregation from E3 to E9
R14. Realization from E12 to E7
R15. Aggregation from E17 to E16
R16. Aggregation from E17 to E15
R17. Realization from E11 to E6
R18. Realization from E11 to E4
R19. Realization from E11 to E5
R20. Realization from E13 to E8
R21. Realization from E13 to E9
R22. Realization from E14 to E10
