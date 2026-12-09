Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 6 relationships.
Title: ServiceDescription

Elements:
E1. BusinessProcess "Software development process"
E2. BusinessService "Software development service"
E3. BusinessInterface "Upwork platform"
E4. BusinessProcess "Design" (inside E1)
E5. BusinessFunction "Testing" (inside E1)
E6. BusinessFunction "Deployment" (inside E1)
E7. BusinessService "Web development service"
E8. BusinessObject "Requirements Set"
E9. BusinessObject "Base Reference Model"
E10. BusinessService "Single page website development"

Relationships:
R1. Triggering from E3 to E2
R2. Specialization from E7 to E2
R3. Specialization from E10 to E7
R4. Realization from E1 to E2
R5. Triggering from E4 to E5
R6. Triggering from E5 to E6
