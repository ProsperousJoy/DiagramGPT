Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 6 hubungan.
Judul: ServiceDescription

Elemen:
E1. BusinessProcess "Software development process"
E2. BusinessService "Software development service"
E3. BusinessInterface "Upwork platform"
E4. BusinessProcess "Design" (di dalam E1)
E5. BusinessFunction "Testing" (di dalam E1)
E6. BusinessFunction "Deployment" (di dalam E1)
E7. BusinessService "Web development service"
E8. BusinessObject "Requirements Set"
E9. BusinessObject "Base Reference Model"
E10. BusinessService "Single page website development"

Hubungan:
R1. Triggering dari E3 ke E2
R2. Specialization dari E7 ke E2
R3. Specialization dari E10 ke E7
R4. Realization dari E1 ke E2
R5. Triggering dari E4 ke E5
R6. Triggering dari E5 ke E6
