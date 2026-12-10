Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 23 relationships.
Title: Cora Guest Service

Elements:
E1. BusinessRole "Guest"
E2. BusinessService "Guest Service"
E3. BusinessRole "Receptionist"
E4. BusinessObject "Menu"
E5. BusinessObject "Bill"
E6. BusinessProcess "Serve Guests"
E7. BusinessRole "Waiter"
E8. BusinessObject "Order"
E9. BusinessProcess "prepare Food"
E10. BusinessRole "Cook"
E11. ApplicationService "Billing Service"
E12. ApplicationService "Order Service"
E13. DataObject "Menu document"
E14. DataObject "Order data"
E15. ApplicationComponent "Restaurant Information System"
E16. DataObject "E-Bill"
E17. TechnologyService "Data Services"
E18. SystemSoftware "DBMS"
E19. Artifact "Order records"

Relationships:
R1. Realization from E6 to E2
R2. Serving from E2 to E1
R3. Serving from E11 to E6
R4. Serving from E12 to E6
R5. Aggregation from E6 to E9
R6. Access with accessType=Write from E6 to E4
R7. Access with accessType=Write from E6 to E5
R8. Realization from E15 to E11
R9. Realization from E15 to E12
R10. Access with accessType=Access from E14 to E15
R11. Assignment from E3 to E6
R12. Assignment from E7 to E6
R13. Assignment from E10 to E9
R14. Access with accessType=Read from E6 to E8
R15. Realization from E14 to E8
R16. Realization from E13 to E4
R17. Access with accessType=ReadWrite from E15 to E16
R18. Realization from E16 to E5
R19. Access with accessType=ReadWrite from E15 to E13
R20. Realization from E18 to E17
R21. Serving from E17 to E15
R22. Access with accessType=ReadWrite from E18 to E19
R23. Realization from E19 to E14
