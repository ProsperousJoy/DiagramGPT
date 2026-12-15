Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Customer & Loyalty Capability Diagram

Elements:
E1. Capability "Customer & Loyalty"
E2. Capability "Customer Communication"
E3. Capability "Feedback & Complaint"
E4. Capability "Customer Profile Management"
E5. Capability "Loyalty"
E6. Capability "Marketing"
E7. BusinessProcess "Marketing & Customer Care"
E8. BusinessProcess "Customer Communications" (inside E7)
E9. BusinessProcess "Feedback & Compliant Management" (inside E7)
E10. BusinessProcess "Customer Profile Management" (inside E7)
E11. BusinessProcess "Loyalty Programs" (inside E7)
E12. BusinessProcess "Direct Marketing" (inside E7)

Relationships:
R1. Realization from E7 to E1
R2. Triggering from E8 to E9
R3. Realization from E8 to E2
R4. Triggering from E9 to E10
R5. Realization from E9 to E3
R6. Triggering from E10 to E11
R7. Realization from E10 to E4
R8. Triggering from E11 to E12
R9. Realization from E11 to E5
R10. Realization from E12 to E6
