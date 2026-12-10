Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 13 hubungan.
Judul: 06. Message verbs by transaction models

Elemen:
E1. DataObject "CONFIRM"
E2. DataObject "PUSH message"
E3. DataObject "PULL message"
E4. DataObject "PUBLISH message"
E5. DataObject "GET"
E6. DataObject "SHOW"
E7. DataObject "PROCESS"
E8. DataObject "SYNC ADD"
E9. DataObject "CANCEL"
E10. DataObject "ACKNOWLEDGE"
E11. DataObject "SYNC CHANGE"
E12. DataObject "SYNC DELETE"
E13. DataObject "RESPOND"
E14. DataObject "CHANGE"

Hubungan:
R1. Specialization dari E10 ke E2
R2. Specialization dari E9 ke E2
R3. Specialization dari E14 ke E2
R4. Specialization dari E1 ke E3
R5. Specialization dari E1 ke E4
R6. Specialization dari E1 ke E2
R7. Specialization dari E5 ke E3
R8. Specialization dari E7 ke E2
R9. Specialization dari E13 ke E2
R10. Specialization dari E6 ke E3
R11. Specialization dari E8 ke E4
R12. Specialization dari E11 ke E4
R13. Specialization dari E12 ke E4
