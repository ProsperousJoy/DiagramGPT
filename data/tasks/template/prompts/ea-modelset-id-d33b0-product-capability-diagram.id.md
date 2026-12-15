Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 11 hubungan.
Judul: Product Capability Diagram

Elemen:
E1. Capability "Product"
E2. Capability "Product Management & Design"
E3. BusinessProcess "Product Process"
E4. BusinessProcess "Define Strategy, Objectives & Methods" (di dalam E3)
E5. BusinessProcess "Product & Service Design" (di dalam E3)
E6. BusinessProcess "Product Development" (di dalam E3)
E7. BusinessProcess "Overview Product Quality" (di dalam E3)
E8. BusinessProcess "Manage Customer Experience" (di dalam E3)

Hubungan:
R1. Composition dari E1 ke E2
R2. Realization dari E3 ke E1
R3. Triggering dari E4 ke E5
R4. Realization dari E4 ke E2
R5. Triggering dari E5 ke E6
R6. Realization dari E5 ke E2
R7. Triggering dari E6 ke E8
R8. Realization dari E6 ke E2
R9. Triggering dari E8 ke E7
R10. Realization dari E8 ke E2
R11. Realization dari E7 ke E2
