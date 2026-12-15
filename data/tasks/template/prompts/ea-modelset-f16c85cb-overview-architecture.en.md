Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 9 relationships.
Title: Overview architecture

Elements:
E1. BusinessRole "Data Authority"
E2. Product "Data Gateway"
E3. Product "Station Directory"
E4. BusinessRole "Train Dispatcher"
E5. Product "Data Station"
E6. BusinessService "Data Storage Service"
E7. Product "Data Train"
E8. BusinessRole "Train Owner"
E9. BusinessRole "Station Owner"

Relationships:
R1. Association from E5 to E6
R2. Association from E5 to E7
R3. Association from E5 to E3
R4. Association from E2 to E5
R5. Association from E1 to E2
R6. Association from E8 to E7
R7. Association from E4 to E7 "dispatches"
R8. Association from E4 to E3
R9. Association from E9 to E5
