Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: Generated View for Application Component

Elements:
E1. BusinessActor "Trading Channel"
E2. BusinessService "Data Interchange Service"
E3. BusinessProcess "Network Process Event Stream"
E4. ApplicationService "Data Application Service"
E5. ApplicationComponent "Enterprise Message System"

Relationships:
R1. Realization from E5 to E4
R2. Serving from E4 to E3
R3. Serving from E2 to E1
R4. Realization from E3 to E2
