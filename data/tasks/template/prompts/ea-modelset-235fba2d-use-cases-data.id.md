Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 11 hubungan.
Judul: Use Cases: data

Elemen:
E1. BusinessRole "Field Find"
E2. BusinessFunction "Find Data"
E3. BusinessRole "Entity Find"
E4. BusinessFunction "Insert Data"
E5. BusinessRole "Entity Insert"
E6. BusinessActor "Authenticated User"
E7. BusinessFunction "Delete Data"
E8. BusinessRole "Entity Delete"
E9. BusinessFunction "Save Data"
E10. BusinessRole "Entity Update"
E11. BusinessFunction "Update Data"
E12. BusinessRole "Entity Update"

Hubungan:
R1. Serving dari E2 ke E3
R2. Serving dari E4 ke E5
R3. Serving dari E9 ke E10
R4. Serving dari E11 ke E10
R5. Serving dari E7 ke E8
R6. Assignment dari E6 ke E3
R7. Assignment dari E6 ke E5
R8. Assignment dari E6 ke E10
R9. Assignment dari E6 ke E8
R10. Specialization dari E1 ke E3
R11. Specialization dari E12 ke E10
