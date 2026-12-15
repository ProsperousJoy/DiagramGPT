Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 9 elemen dan 5 hubungan.
Judul: eShop

Elemen:
E1. Class "Customer"
E2. Operation "newCustomer" (di dalam E1)
E3. Class "GoldCustomer"
E4. Class "Portal"
E5. Operation "removeGoldCategory" (di dalam E4)
E6. Class "Sale"
E7. Operation "addSaleLine" (di dalam E6)
E8. Class "SaleLine"
E9. Class "Product"

Hubungan:
R1. Generalization dari E3 ke E1
R2. Association dengan aggregation=composite dari E1 ke E6 "Purchases"
R3. Association dengan aggregation=composite dari E6 ke E8 "IncludedIn"
R4. Association dari E8 ke E9
R5. Association dari E4 ke E1 "RegisteredIn"
