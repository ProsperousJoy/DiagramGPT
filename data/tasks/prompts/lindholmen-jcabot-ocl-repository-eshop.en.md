Draw the following UML diagram in UML XMI. It has 9 elements and 5 relationships.
Title: eShop

Elements:
E1. Class "Customer"
E2. Operation "newCustomer" (inside E1)
E3. Class "GoldCustomer"
E4. Class "Portal"
E5. Operation "removeGoldCategory" (inside E4)
E6. Class "Sale"
E7. Operation "addSaleLine" (inside E6)
E8. Class "SaleLine"
E9. Class "Product"

Relationships:
R1. Generalization from E3 to E1
R2. Association with aggregation=composite from E1 to E6 "Purchases"
R3. Association with aggregation=composite from E6 to E8 "IncludedIn"
R4. Association from E8 to E9
R5. Association from E4 to E1 "RegisteredIn"
