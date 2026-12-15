Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 9 hubungan.
Judul: Overview

Elemen:
E1. BusinessActor "Individual"
E2. BusinessActor "Organization"
E3. Product "Data Gateway"
E4. BusinessActor "Data Authority"
E5. Product "Data Station"
E6. BusinessObject "Data" (di dalam E5)
E7. BusinessRole "Data Consumer"
E8. BusinessRole "Data Provider"
E9. BusinessObject "Train"

Hubungan:
R1. Serving dari E3 ke E1 "owner"
R2. Association dari E3 ke E5 "connectsTo"
R3. Serving dari E5 ke E8 "providesData"
R4. Serving dari E5 ke E7 "usesData"
R5. Serving dari E5 ke E4 "owner"
R6. Specialization dari E1 ke E4
R7. Specialization dari E2 ke E4
R8. Association dari E9 ke E5 "visits"
R9. Association dari E9 ke E7 "owner"
