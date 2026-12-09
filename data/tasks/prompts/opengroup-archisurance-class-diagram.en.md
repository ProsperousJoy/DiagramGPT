Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 10 relationships.
Title: Class Diagram

Elements:
E1. BusinessObject "Customer Record"
E2. BusinessObject "Insurance File"
E3. BusinessObject "Insurance Request"
E4. BusinessObject "Insurance Policy"
E5. BusinessObject "Claim"
E6. BusinessObject "Travel Insurance Policy"
E7. BusinessObject "Homeowner's Insurance Policy"
E8. BusinessObject "Auto Insurance Policy"
E9. BusinessObject "Legal Expense Insurance Policy"

Relationships:
R1. Composition from E2 to E4
R2. Composition from E2 to E3
R3. Composition from E2 to E5
R4. Association from E4 to E5
R5. Aggregation from E1 to E2
R6. Association from E3 to E4
R7. Specialization from E9 to E4
R8. Specialization from E6 to E4
R9. Specialization from E8 to E4
R10. Specialization from E7 to E4
