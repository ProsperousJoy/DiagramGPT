Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: Train Station business interaction

Elemen:
E1. BusinessRole "Data Consumer"
E2. Product "Data Station"
E3. BusinessService "Personal Health Train"
E4. BusinessService "Secure Runtime Environment" (di dalam E2)
E5. BusinessObject "Data" (di dalam E2)
E6. BusinessProcess "Algorithm" (di dalam E3)

Hubungan:
R1. Serving dari E3 ke E1
R2. Flow dari E6 ke E4 "runs at"
R3. Serving dari E2 ke E1 "usesData"
R4. Access dengan accessType=Write dari E4 ke E5
