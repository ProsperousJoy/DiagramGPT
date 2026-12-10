Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: Value stream

Elemen:
E1. ValueStream "Produce steel products"
E2. ValueStream "Procure raw materials" (di dalam E1)
E3. ValueStream "Manufacture steel products" (di dalam E1)
E4. ValueStream "Store products" (di dalam E1)
E5. ValueStream "Sell products" (di dalam E1)
E6. ValueStream "Distribute products" (di dalam E1)

Hubungan:
R1. Triggering dari E5 ke E6
R2. Triggering dari E4 ke E5
R3. Triggering dari E3 ke E4
R4. Triggering dari E2 ke E3
