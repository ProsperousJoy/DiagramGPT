Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 6 relationships.
Title: 007 An Application Using Another Applicaiton

Elements:
E1. BusinessProcess "Business Process"
E2. ApplicationService "A (Application Service)"
E3. ApplicationComponent "A (Application Component)"
E4. ApplicationFunction "A (Application Function)"
E5. ApplicationService "B (Application Service)"
E6. ApplicationFunction "B (Application Function)"
E7. ApplicationComponent "B (Application Component)"

Relationships:
R1. Assignment from E3 to E4
R2. Assignment from E7 to E6
R3. Realization from E4 to E2
R4. Realization from E6 to E5
R5. Serving from E5 to E4
R6. Serving from E2 to E1
