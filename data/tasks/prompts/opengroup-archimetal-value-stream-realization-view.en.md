Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 12 relationships.
Title: Value stream realization view

Elements:
E1. ValueStream "Produce steel products"
E2. ValueStream "Procure raw materials" (inside E1)
E3. ValueStream "Manufacture steel products" (inside E1)
E4. ValueStream "Store products" (inside E1)
E5. ValueStream "Sell products" (inside E1)
E6. ValueStream "Distribute products" (inside E1)
E7. BusinessFunction "Procurement"
E8. BusinessFunction "Production"
E9. BusinessFunction "Customer relationship management"
E10. BusinessFunction "Sales"
E11. BusinessFunction "Commercial"
E12. BusinessFunction "Logistics"
E13. BusinessFunction "Distribution"

Relationships:
R1. Realization from E12 to E6
R2. Realization from E12 to E4
R3. Realization from E8 to E3
R4. Realization from E7 to E2
R5. Realization from E10 to E5
R6. Realization from E13 to E6
R7. Triggering from E5 to E6
R8. Triggering from E4 to E5
R9. Triggering from E3 to E4
R10. Triggering from E2 to E3
R11. Realization from E9 to E5
R12. Realization from E11 to E5
