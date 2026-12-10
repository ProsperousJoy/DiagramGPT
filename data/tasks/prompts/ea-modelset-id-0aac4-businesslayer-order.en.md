Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 4 relationships.
Title: BusinessLayer-Order

Elements:
E1. BusinessProcess "Handle Hospital Meal Order Process"
E2. BusinessProcess "Filter for current patient" (inside E1)
E3. BusinessProcess "Start the meal order" (inside E1)
E4. BusinessProcess "Get offered menu" (inside E1)
E5. BusinessProcess "Order Submission Process" (inside E1)
E6. BusinessObject "Order"

Relationships:
R1. Triggering from E3 to E4
R2. Triggering from E2 to E5
R3. Access with accessType=Write from E5 to E6
R4. Triggering from E4 to E2
