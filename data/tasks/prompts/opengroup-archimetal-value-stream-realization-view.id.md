Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 12 hubungan.
Judul: Value stream realization view

Elemen:
E1. ValueStream "Produce steel products"
E2. ValueStream "Procure raw materials" (di dalam E1)
E3. ValueStream "Manufacture steel products" (di dalam E1)
E4. ValueStream "Store products" (di dalam E1)
E5. ValueStream "Sell products" (di dalam E1)
E6. ValueStream "Distribute products" (di dalam E1)
E7. BusinessFunction "Procurement"
E8. BusinessFunction "Production"
E9. BusinessFunction "Customer relationship management"
E10. BusinessFunction "Sales"
E11. BusinessFunction "Commercial"
E12. BusinessFunction "Logistics"
E13. BusinessFunction "Distribution"

Hubungan:
R1. Realization dari E12 ke E6
R2. Realization dari E12 ke E4
R3. Realization dari E8 ke E3
R4. Realization dari E7 ke E2
R5. Realization dari E10 ke E5
R6. Realization dari E13 ke E6
R7. Triggering dari E5 ke E6
R8. Triggering dari E4 ke E5
R9. Triggering dari E3 ke E4
R10. Triggering dari E2 ke E3
R11. Realization dari E9 ke E5
R12. Realization dari E11 ke E5
