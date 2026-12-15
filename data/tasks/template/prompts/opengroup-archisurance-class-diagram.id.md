Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 10 hubungan.
Judul: Class Diagram

Elemen:
E1. BusinessObject "Customer Record"
E2. BusinessObject "Insurance File"
E3. BusinessObject "Insurance Request"
E4. BusinessObject "Insurance Policy"
E5. BusinessObject "Claim"
E6. BusinessObject "Travel Insurance Policy"
E7. BusinessObject "Homeowner's Insurance Policy"
E8. BusinessObject "Auto Insurance Policy"
E9. BusinessObject "Legal Expense Insurance Policy"

Hubungan:
R1. Composition dari E2 ke E4
R2. Composition dari E2 ke E3
R3. Composition dari E2 ke E5
R4. Association dari E4 ke E5
R5. Aggregation dari E1 ke E2
R6. Association dari E3 ke E4
R7. Specialization dari E9 ke E4
R8. Specialization dari E6 ke E4
R9. Specialization dari E8 ke E4
R10. Specialization dari E7 ke E4
