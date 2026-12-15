Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 15 hubungan.
Judul: Generated View for Software Requirement

Elemen:
E1. BusinessObject "Customers"
E2. BusinessRole "Customer Business Role"
E3. BusinessObject "Delivery"
E4. BusinessObject "Invoice"
E5. BusinessObject "Request for Quote"
E6. Requirement "Software Requirement"
E7. BusinessObject "Order line"
E8. BusinessObject "Product"
E9. BusinessObject "Business Object"
E10. Constraint "Software Constraint"
E11. Contract "Contract"
E12. Goal "Product Goal"
E13. BusinessEvent "Succesful Transaction Event"

Hubungan:
R1. Composition dari E6 ke E10
R2. Influence dari E12 ke E6
R3. Realization dari E13 ke E12
R4. Specialization dari E11 ke E9
R5. Composition dari E9 ke E5
R6. Association dari E3 ke E5
R7. Association dari E4 ke E1
R8. Association dari E4 ke E5
R9. Association dari E8 ke E7
R10. Association dari E5 ke E1
R11. Composition dari E5 ke E7
R12. Access dengan accessType=Write dari E2 ke E9
R13. Triggering dari E2 ke E13
R14. Influence dari E2 ke E6
R15. Influence dari E2 ke E10
