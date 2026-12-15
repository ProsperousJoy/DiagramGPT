Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 6 hubungan.
Judul: Generated View for Business Object

Elemen:
E1. BusinessObject "Customers"
E2. BusinessObject "Invoice"
E3. BusinessObject "Request for Quote"
E4. BusinessObject "Delivery"
E5. BusinessObject "Order line"
E6. BusinessObject "Product"

Hubungan:
R1. Association dari E6 ke E5
R2. Composition dari E3 ke E5
R3. Association dari E3 ke E1
R4. Association dari E2 ke E3
R5. Association dari E2 ke E1
R6. Association dari E4 ke E3
