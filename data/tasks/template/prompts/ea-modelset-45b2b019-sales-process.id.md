Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 9 hubungan.
Judul: Sales Process

Elemen:
E1. BusinessProcess "Prospecting"
E2. BusinessProcess "Solutioning"
E3. BusinessProcess "Deal closing"
E4. BusinessProcess "Onboarding"
E5. ApplicationProcess "Create prospect"
E6. ApplicationProcess "Create Case and activities"
E7. ApplicationProcess "Change status"

Hubungan:
R1. Triggering dari E1 ke E2
R2. Triggering dari E2 ke E3
R3. Triggering dari E3 ke E4
R4. Realization dari E5 ke E1
R5. Triggering dari E5 ke E6
R6. Realization dari E6 ke E2
R7. Realization dari E6 ke E3
R8. Triggering dari E6 ke E7
R9. Realization dari E7 ke E4
