Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: ex1c

Elemen:
E1. Requirement "Provide Online Portfolio and Claims Management"
E2. Requirement "Provide Online Portfolio Information"
E3. Requirement "Provide Online Claim Information"
E4. Requirement "Provide Online Claim Submission"
E5. Product "Online Insurance Portfolio and Claims Management"
E6. Contract "Online Insurance Portfolio and Claims Management Contract" (di dalam E5)
E7. ApplicationService "Enter Porfolio Updates" (di dalam E5)
E8. ApplicationService "Access Portfolio Information" (di dalam E5)
E9. ApplicationService "Access Invoice Information" (di dalam E5)
E10. ApplicationService "Claim Status" (di dalam E5)
E11. ApplicationService "Claim Submission" (di dalam E5)

Hubungan:
R1. Aggregation dari E1 ke E4
R2. Aggregation dari E1 ke E2
R3. Aggregation dari E1 ke E3
R4. Realization dari E5 ke E1
R5. Realization dari E9 ke E2
R6. Realization dari E8 ke E2
R7. Realization dari E10 ke E3
R8. Realization dari E11 ke E4
R9. Realization dari E7 ke E2
