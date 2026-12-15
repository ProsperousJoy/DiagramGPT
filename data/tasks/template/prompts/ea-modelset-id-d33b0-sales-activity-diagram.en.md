Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 17 relationships.
Title: Sales Activity Diagram

Elements:
E1. Artifact "Seat Inventory"
E2. Artifact "Sales Channel Strategy Documentation"
E3. Artifact "Ticket/Booking Status"
E4. BusinessProcess "Sales Process"
E5. BusinessProcess "Define Sales Channel Strategy" (inside E4)
E6. BusinessProcess "Inventory Management" (inside E4)
E7. BusinessProcess "Sales Channel Management" (inside E4)
E8. BusinessProcess "Sales" (inside E4)
E9. BusinessProcess "Reservation of Tickets" (inside E4)
E10. Artifact "Waiting List"
E11. Artifact "Sales KPIs"
E12. Artifact "Sales Report"
E13. Artifact "Booking Status"
E14. Artifact "Accounts Responsibilities"
E15. Artifact "Coordination Document"
E16. Artifact "Fare Information"

Relationships:
R1. Triggering from E5 to E6
R2. Access with accessType=Read from E5 to E2
R3. Access with accessType=Write from E5 to E14
R4. Access with accessType=Write from E5 to E16
R5. Triggering from E6 to E7
R6. Access with accessType=Read from E6 to E1
R7. Access with accessType=Read from E6 to E3
R8. Access with accessType=Write from E6 to E10
R9. Access with accessType=Write from E6 to E11
R10. Triggering from E7 to E8
R11. Access with accessType=Read from E7 to E11
R12. Access with accessType=Write from E7 to E15
R13. Access with accessType=Write from E7 to E12
R14. Triggering from E8 to E9
R15. Access with accessType=Read from E8 to E12
R16. Access with accessType=Write from E8 to E13
R17. Access with accessType=Read from E9 to E13
