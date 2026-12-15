Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 20 relationships.
Title: Ground Ops Capability Diagram

Elements:
E1. Capability "Ground Operations"
E2. Capability "Station Management"
E3. Capability "Airport Infrastructure"
E4. Capability "Ground Staff Management"
E5. Capability "Passenger Services"
E6. Capability "Baggage Services"
E7. Capability "Load Planning"
E8. BusinessProcess "Ground Ops Process"
E9. BusinessProcess "Aircraft Departure Operations" (inside E8)
E10. BusinessProcess "Aircraft Servicing Operations" (inside E8)
E11. BusinessProcess "Pre-Checkin" (inside E8)
E12. BusinessProcess "Accept Baggage" (inside E8)
E13. BusinessProcess "Plan On Load" (inside E8)
E14. BusinessProcess "Redirect Baggage" (inside E8)
E15. BusinessProcess "Control On Load" (inside E8)
E16. BusinessProcess "Check-in Passenger" (inside E8)
E17. BusinessProcess "Reconcile Baggage" (inside E8)
E18. BusinessProcess "Provide Load Information" (inside E8)
E19. BusinessProcess "Boarding" (inside E8)
E20. BusinessProcess "Post Check-in" (inside E8)

Relationships:
R1. Composition from E1 to E4
R2. Composition from E1 to E3
R3. Composition from E1 to E7
R4. Composition from E1 to E2
R5. Composition from E1 to E6
R6. Composition from E1 to E5
R7. Realization from E13 to E7
R8. Realization from E15 to E7
R9. Realization from E18 to E7
R10. Realization from E11 to E5
R11. Realization from E10 to E3
R12. Realization from E10 to E2
R13. Realization from E20 to E5
R14. Realization from E16 to E5
R15. Realization from E19 to E5
R16. Realization from E12 to E6
R17. Realization from E17 to E6
R18. Realization from E14 to E6
R19. Realization from E9 to E2
R20. Realization from E9 to E3
