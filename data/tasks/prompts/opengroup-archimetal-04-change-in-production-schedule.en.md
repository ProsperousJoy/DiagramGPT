Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 16 relationships.
Title: 04. Change in production schedule

Elements:
E1. BusinessObject "Order Status"
E2. BusinessObject "Schedule Confirmation (Global)"
E3. BusinessObject "Schedule Confirmation (Local)"
E4. BusinessObject "Production Confirmation"
E5. BusinessFunction "Enterprise: Marketing & Sales"
E6. BusinessFunction "Enterprise: Order Processing"
E7. BusinessFunction "Enterprise: Production Scheduling (Global)"
E8. BusinessFunction "Control: Production Scheduling (Local)"
E9. BusinessFunction "Control: Production Control"
E10. BusinessObject "Order"
E11. BusinessObject "Production Requirement"
E12. BusinessObject "Production Schedule Update (Site/Area-Specific)"
E13. BusinessObject "Production Schedule (Cell/Unit/Line-Specific)"

Relationships:
R1. Access with accessType=Read from E9 to E13
R2. Access with accessType=Write from E9 to E4
R3. Access with accessType=Write from E8 to E13
R4. Access with accessType=Read from E8 to E12
R5. Access with accessType=Write from E8 to E3
R6. Access with accessType=Read from E8 to E4
R7. Access with accessType=Write from E5 to E10
R8. Access with accessType=Read from E5 to E1
R9. Access with accessType=Read from E6 to E10
R10. Access with accessType=Write from E6 to E11
R11. Access with accessType=Write from E6 to E1
R12. Access with accessType=Read from E6 to E2
R13. Access with accessType=Access from E7 to E12
R14. Access with accessType=Read from E7 to E11
R15. Access with accessType=Write from E7 to E2
R16. Access with accessType=Read from E7 to E3
