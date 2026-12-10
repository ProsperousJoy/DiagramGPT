Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 9 relationships.
Title: Trust management

Elements:
E1. BusinessRole "Certificate Authority"
E2. DataObject "Trust List"
E3. DataObject "Competent Authority Certificate"
E4. DataObject "SMP Provider Certificate"
E5. DataObject "Access Point Provider's Certificate"
E6. BusinessRole "Competent Authority"
E7. BusinessRole "SMP Service Provider"
E8. BusinessRole "Access Point Provider"

Relationships:
R1. Association from E1 to E3 "issues"
R2. Association from E1 to E4 "issues"
R3. Association from E1 to E5 "issues"
R4. Association from E6 to E3 "has been issued a"
R5. Association from E7 to E4 "has been issued a"
R6. Association from E8 to E5
R7. Aggregation from E2 to E4
R8. Aggregation from E2 to E3
R9. Aggregation from E2 to E5
