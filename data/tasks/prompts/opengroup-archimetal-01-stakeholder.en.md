Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 11 relationships.
Title: 01. Stakeholder

Elements:
E1. Stakeholder "Customer"
E2. Stakeholder "Building products manufacturer"
E3. Goal "Complete building"
E4. Driver "On-time delivery"
E5. Goal "Manufacture beams"
E6. Goal "Obtain beams"
E7. Assessment "Order already designed and priced"
E8. Assessment "Price out-of-date"
E9. Assessment "Design still valid"

Relationships:
R1. Association from E1 to E3
R2. Association from E1 to E4
R3. Association from E2 to E4
R4. Association from E2 to E5
R5. Aggregation from E3 to E6
R6. Association from E3 to E4
R7. Association from E6 to E7
R8. Association from E4 to E7
R9. Association from E5 to E4
R10. Influence from E8 to E7
R11. Influence from E9 to E7
