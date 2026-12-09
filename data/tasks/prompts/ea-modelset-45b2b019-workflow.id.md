Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 13 hubungan.
Judul: Workflow

Elemen:
E1. BusinessRole "Member"
E2. BusinessRole "Workshop Team"
E3. BusinessRole "Author"
E4. BusinessRole "Team Lead"
E5. BusinessRole "Reviewers"
E6. BusinessProcess "Phase I - Initial Outline"
E7. BusinessProcess "QR1/2"
E8. BusinessProcess "Internal interview (review)"
E9. BusinessProcess "Phase II - In-depth Research,"
E10. BusinessProcess "QR3/4"
E11. BusinessProcess "External Interviews"
E12. BusinessProcess "Phase III - Inititial assembly"
E13. BusinessProcess "QR5"
E14. BusinessProcess "review draft blueprint"
E15. BusinessProcess "Phase III - Final assembly"
E16. BusinessProcess "QR6"
E17. BusinessProcess "Submit to publishing"
E18. BusinessProcess "Workshop=inize"

Hubungan:
R1. Triggering dari E6 ke E7
R2. Triggering dari E12 ke E13
R3. Triggering dari E9 ke E10
R4. Serving dari E9 ke E11
R5. Triggering dari E15 ke E16
R6. Triggering dari E17 ke E18
R7. Triggering dari E8 ke E9
R8. Triggering dari E7 ke E8
R9. Triggering dari E10 ke E12
R10. Triggering dari E13 ke E14
R11. Triggering dari E16 ke E17
R12. Triggering dari E14 ke E15
R13. Assignment dari E2 ke E18
