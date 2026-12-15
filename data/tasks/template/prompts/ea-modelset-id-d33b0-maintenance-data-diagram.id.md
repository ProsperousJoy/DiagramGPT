Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 3 hubungan.
Judul: Maintenance Data Diagram

Elemen:
E1. BusinessObject "<<InformationObject>> Offering"
E2. BusinessObject "Service" (di dalam E1)
E3. BusinessObject "Quality Report"
E4. BusinessObject "Maintenance/Testing Data"
E5. BusinessObject "Air/Ground Products" (di dalam E1)

Hubungan:
R1. Aggregation dari E5 ke E2
R2. Association dari E3 ke E1
R3. Aggregation dari E4 ke E3
