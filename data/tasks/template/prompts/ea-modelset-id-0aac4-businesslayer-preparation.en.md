Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 3 relationships.
Title: BusinessLayer- Preparation

Elements:
E1. BusinessProcess "Order Preparation Process"
E2. BusinessProcess "Get Order" (inside E1)
E3. BusinessProcess "Preparation Planning" (inside E1)
E4. BusinessProcess "Preparation" (inside E1)
E5. BusinessObject "Order"

Relationships:
R1. Access with accessType=Read from E2 to E5
R2. Triggering from E2 to E3
R3. Triggering from E3 to E4
