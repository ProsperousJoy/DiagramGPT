Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 14 hubungan.
Judul: Ecosystem Map

Elemen:
E1. Meaning "Product Information"
E2. Value "Insurance Premiums"
E3. BusinessActor "ArchiSurance"
E4. BusinessActor "Insurance Intermediary"
E5. Value "Commission"
E6. Meaning "Insurance Policy"
E7. Meaning "Product Offering"
E8. Value "Insurance Premium"
E9. Product "Insurance"
E10. BusinessActor "Customer"

Hubungan:
R1. Flow dari E3 ke E4
R2. Association dari R1 ke E1
R3. Flow dari E3 ke E10
R4. Association dari R3 ke E9
R5. Flow dari E3 ke E4
R6. Association dari R5 ke E5
R7. Flow dari E3 ke E10
R8. Association dari R7 ke E6
R9. Flow dari E4 ke E10
R10. Association dari R9 ke E7
R11. Flow dari E4 ke E3
R12. Association dari R11 ke E2
R13. Flow dari E10 ke E4
R14. Association dari R13 ke E8
