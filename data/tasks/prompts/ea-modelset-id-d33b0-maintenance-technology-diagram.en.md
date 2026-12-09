Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 8 relationships.
Title: Maintenance Technology Diagram

Elements:
E1. ApplicationService "Product Maintenance Application"
E2. ApplicationFunction "Analytics"
E3. ApplicationFunction "Monitoring"
E4. ApplicationFunction "Testing"
E5. ApplicationFunction "Maintenance"
E6. ApplicationComponent "Product Maintenance"

Relationships:
R1. Assignment from E6 to E5
R2. Assignment from E6 to E4
R3. Assignment from E6 to E3
R4. Assignment from E6 to E2
R5. Realization from E2 to E1
R6. Realization from E3 to E1
R7. Realization from E4 to E1
R8. Realization from E5 to E1
