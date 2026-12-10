Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: Cargo Data Diagram

Elements:
E1. BusinessObject "Freight Document"
E2. BusinessObject "Freight"
E3. BusinessObject "Unit Load Device"
E4. BusinessObject "Flight"
E5. BusinessObject "Load Document"
E6. BusinessObject "Cargo/Mail"

Relationships:
R1. Aggregation from E4 to E3
R2. Aggregation from E3 to E2
R3. Association from E1 to E2
R4. Association from E6 to E2
R5. Aggregation from E5 to E6
