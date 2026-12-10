Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 6 relationships.
Title: Generated View for Business Object

Elements:
E1. BusinessObject "Customers"
E2. BusinessObject "Invoice"
E3. BusinessObject "Request for Quote"
E4. BusinessObject "Delivery"
E5. BusinessObject "Order line"
E6. BusinessObject "Product"

Relationships:
R1. Association from E6 to E5
R2. Composition from E3 to E5
R3. Association from E3 to E1
R4. Association from E2 to E3
R5. Association from E2 to E1
R6. Association from E4 to E3
