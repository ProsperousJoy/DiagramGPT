Draw the following UML diagram in UML XMI. It has 12 elements and 12 relationships.
Title: UseCase_AirportCheckIn

Elements:
E1. Actor "Minor Passenger"
E2. Actor "Passenger With Special Needs"
E3. Actor "Tour Guide"
E4. Actor "Passenger"
E5. Component "Airport"
E6. UseCase "Group Check-In" (inside E5)
E7. UseCase "Individual Check-In" (inside E5)
E8. UseCase "Baggage Check-In" (inside E5)
E9. UseCase "Security Screening" (inside E5)
E10. UseCase "Kiosk Check-In" (inside E5)
E11. UseCase "Counter Check-In" (inside E5)
E12. UseCase "Bandage handling" (inside E5)

Relationships:
R1. Generalization from E1 to E4
R2. Generalization from E2 to E4
R3. Generalization from E3 to E4
R4. Association from E6 to E3
R5. Association from E7 to E4
R6. Association from E9 to E4
R7. Include from E6 to E7
R8. Extend from E8 to E7
R9. Extend from E12 to E11
R10. Extend from E12 to E10
R11. Generalization from E11 to E7
R12. Generalization from E10 to E7
