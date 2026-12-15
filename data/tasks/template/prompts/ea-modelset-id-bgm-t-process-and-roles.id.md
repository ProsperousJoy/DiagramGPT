Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 5 hubungan.
Judul: Process and Roles

Elemen:
E1. BusinessRole "Role 2"
E2. BusinessService "Service"
E3. BusinessProcess "BProcess"
E4. BusinessObject "Object"
E5. BusinessRole "Role"
E6. BusinessProcess "Process 1" (di dalam E3)
E7. BusinessProcess "Process 2" (di dalam E3)

Hubungan:
R1. Triggering dari E6 ke E7
R2. Realization dari E3 ke E2
R3. Serving dari E2 ke E1
R4. Assignment dari E5 ke E3
R5. Access dengan accessType=ReadWrite dari E3 ke E4
