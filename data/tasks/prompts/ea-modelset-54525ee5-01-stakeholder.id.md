Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 11 hubungan.
Judul: 01. Stakeholder

Elemen:
E1. Stakeholder "Builder"
E2. Stakeholder "Building products manufacturer"
E3. Goal "Complete building"
E4. Driver "On-time delivery"
E5. Goal "Manufacture beams"
E6. Goal "Obtain beams"
E7. Assessment "Order already designed and priced"
E8. Assessment "Price out-of-date"
E9. Assessment "Design still valid"

Hubungan:
R1. Association dari E1 ke E4
R2. Association dari E1 ke E3
R3. Association dari E2 ke E5
R4. Association dari E2 ke E4
R5. Aggregation dari E3 ke E6
R6. Association dari E3 ke E4
R7. Association dari E6 ke E7
R8. Association dari E4 ke E7
R9. Association dari E5 ke E4
R10. Aggregation dari E7 ke E9
R11. Aggregation dari E7 ke E8
