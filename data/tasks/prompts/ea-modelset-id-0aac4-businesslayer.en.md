Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 8 relationships.
Title: BusinessLayer

Elements:
E1. BusinessActor "Hospital"
E2. BusinessRole "Healthcare Worker"
E3. BusinessService "Meal order submission Service"
E4. BusinessInterface "WebApp"
E5. BusinessFunction "Handling Hospital Catering"
E6. BusinessProcess "Handling Hospital Catering"
E7. BusinessEvent "Hospital Requests New Order"
E8. BusinessProcess "Handle Hospital Meal Order Process" (inside E6)
E9. BusinessProcess "Order Preparation Process" (inside E6)

Relationships:
R1. Assignment from E4 to E3
R2. Serving from E3 to E2
R3. Serving from E7 to E8
R4. Serving from E5 to E1
R5. Composition from E5 to E6
R6. Assignment from E1 to E2
R7. Realization from E8 to E3
R8. Triggering from E8 to E9
