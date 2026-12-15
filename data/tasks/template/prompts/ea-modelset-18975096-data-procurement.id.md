Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 6 hubungan.
Judul: Data Procurement

Elemen:
E1. ApplicationInteraction "Personal Data Connection Interaction"
E2. Product "Data Gateway"
E3. ApplicationInterface "Data Procurement Interface" (di dalam E2)
E4. ApplicationService "Data Procurement Service" (di dalam E2)
E5. ApplicationService "Gateway Storage Service" (di dalam E2)
E6. ApplicationService "Gateway Data Access Service" (di dalam E2)
E7. ApplicationService "Gateway Metadata Service" (di dalam E2)

Hubungan:
R1. Serving dari E5 ke E6
R2. Serving dari E5 ke E7
R3. Serving dari E5 ke E4
R4. Serving dari E6 ke E7
R5. Serving dari E4 ke E3
R6. Association dari E1 ke E3
