Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 12 relationships.
Title: 2. Model Development Process

Elements:
E1. BusinessProcess "Create/Maintain Vendor enterprise Physical Model"
E2. BusinessProcess "Create/Extend Enterprise Logical Model"
E3. BusinessProcess "Create/Extend Enterprise Physical Model"
E4. BusinessProcess "Create/Extend Conceptual model"
E5. BusinessProcess "Create/Extend Analytical Model"
E6. BusinessProcess "Create/Extend Analytical DBMS Physical Model"
E7. BusinessProcess "Create/Extent Analytical Logical Model"
E8. BusinessProcess "Model Deployment"
E9. BusinessProcess "refine (specific) message model"
E10. BusinessProcess "Create message schema artefacts"
E11. BusinessProcess "Create/Extent messsage model"

Relationships:
R1. Triggering from E4 to E11
R2. Triggering from E4 to E2
R3. Triggering from E7 to E5
R4. Triggering from E11 to E9
R5. Triggering from E9 to E10
R6. Triggering from E10 to E8
R7. Triggering from E2 to E3
R8. Triggering from E2 to E7
R9. Triggering from E3 to E1
R10. Triggering from E1 to E8
R11. Triggering from E5 to E6
R12. Triggering from E6 to E8
