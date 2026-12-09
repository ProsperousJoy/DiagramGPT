Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: Data Gateway

Elemen:
E1. Product "Data Gateway"
E2. ApplicationInterface "Data Procurement Interface" (di dalam E1)
E3. ApplicationService "Data Procurement Service" (di dalam E1)
E4. ApplicationService "Gateway Storage Service" (di dalam E1)
E5. ApplicationService "Gateway Data Access Service" (di dalam E1)
E6. ApplicationService "Gateway Metadata Service" (di dalam E1)

Hubungan:
R1. Serving dari E4 ke E5
R2. Serving dari E4 ke E3
R3. Serving dari E4 ke E6
R4. Serving dari E5 ke E6
R5. Serving dari E3 ke E2
