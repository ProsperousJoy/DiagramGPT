Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 4 relationships.
Title: Value stream

Elements:
E1. ValueStream "Produce steel products"
E2. ValueStream "Procure raw materials" (inside E1)
E3. ValueStream "Manufacture steel products" (inside E1)
E4. ValueStream "Store products" (inside E1)
E5. ValueStream "Sell products" (inside E1)
E6. ValueStream "Distribute products" (inside E1)

Relationships:
R1. Triggering from E5 to E6
R2. Triggering from E4 to E5
R3. Triggering from E3 to E4
R4. Triggering from E2 to E3
