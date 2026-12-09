Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 7 relationships.
Title: Migration Plan

Elements:
E1. Plateau "Cloud provider selection and configuration"
E2. Plateau "Appliances setup and configuration"
E3. Plateau "Applications testing on new infrastructure"
E4. Plateau "Baseline EA"
E5. Plateau "Target EA"
E6. AndJunction "Junction"
E7. OrJunction "Junction"

Relationships:
R1. Triggering from E4 to E6
R2. Triggering from E1 to E2
R3. Triggering from E6 to E1
R4. Triggering from E6 to E7
R5. Triggering from E3 to E7
R6. Triggering from E7 to E5
R7. Triggering from E2 to E3
