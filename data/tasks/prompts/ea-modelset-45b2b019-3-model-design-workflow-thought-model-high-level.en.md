Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 8 relationships.
Title: 3. Model Design workflow - Thought model - high level

Elements:
E1. BusinessProcess "Create/Extend Conceptual model"
E2. BusinessProcess "Create/Extend Enterprise Logical Model"
E3. BusinessProcess "Create/Extend Enterprise Physical Model"
E4. BusinessProcess "Model Deployment"
E5. BusinessProcess "Create/extend analytical Logical Model"
E6. BusinessProcess "Create Extend Analytical Physical model"
E7. BusinessProcess "Create Extend Message Model"

Relationships:
R1. Triggering from E1 to E2
R2. Triggering from E1 to E7
R3. Triggering from E2 to E3
R4. Triggering from E2 to E5
R5. Triggering from E3 to E4
R6. Triggering from E5 to E6
R7. Triggering from E6 to E4
R8. Triggering from E7 to E4
