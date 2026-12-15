Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 2 hubungan.
Judul: Business Product View

Elemen:
E1. BusinessRole "Customer"
E2. Value "Be Insured"
E3. Container "Travel Insurance"
E4. BusinessService "Insurance Application Service" (di dalam E3)
E5. BusinessService "Premium Payment Service" (di dalam E3)
E6. BusinessService "Customer Information Service" (di dalam E3)
E7. Contract "Travel Insurance Policy" (di dalam E3)
E8. BusinessService "Claim Registration Service" (di dalam E3)
E9. BusinessService "Customer data mutation Service" (di dalam E3)
E10. BusinessService "Claims Payment Service" (di dalam E3)

Hubungan:
R1. Association dari E1 ke E2
R2. Association dari E2 ke E5
