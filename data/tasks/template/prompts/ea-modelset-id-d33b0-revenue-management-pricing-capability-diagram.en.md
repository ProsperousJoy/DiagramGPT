Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Revenue Management & Pricing Capability Diagram

Elements:
E1. Capability "Revenue Management & Pricing"
E2. Capability "Forecast & Optimization"
E3. Capability "Group Bookings"
E4. Capability "Availability Management"
E5. Capability "Pricing"
E6. BusinessProcess "Revenue Management & Pricing Process"
E7. BusinessProcess "Govern Capacity" (inside E6)
E8. BusinessProcess "Secure Revenue Integrity" (inside E6)
E9. BusinessProcess "Define Strategy, Objectives & Methods" (inside E6)
E10. BusinessProcess "Analyze Market & Define Tactics" (inside E6)
E11. BusinessProcess "Create Proposal" (inside E6)
E12. BusinessProcess "Govern Proposal" (inside E6)

Relationships:
R1. Realization from E6 to E1
R2. Triggering from E9 to E10
R3. Triggering from E10 to E11
R4. Triggering from E11 to E12
R5. Triggering from E12 to E7
R6. Triggering from E7 to E8
R7. Composition from E1 to E3
R8. Composition from E1 to E4
R9. Composition from E1 to E5
R10. Composition from E1 to E2
