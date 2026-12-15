Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 14 hubungan.
Judul: Process customer order_new

Elemen:
E1. BusinessProcess "Process customer order"
E2. BusinessEvent "Customer order registered"
E3. BusinessProcess "Check availability" (di dalam E1)
E4. BusinessProcess "Create production order" (di dalam E1)
E5. BusinessProcess "Create shipping order" (di dalam E1)
E6. BusinessProcess "Update customer order" (di dalam E1)
E7. BusinessActor "Production center"
E8. BusinessObject "Shipping order data"
E9. BusinessObject "Inventory data"
E10. BusinessObject "Production order data"
E11. BusinessObject "Customer order data"
E12. BusinessObject "Distributor data"
E13. BusinessEvent "Customer order update"

Hubungan:
R1. Access dengan accessType=Write dari E6 ke E11
R2. Triggering dari E6 ke E13
R3. Triggering dari E4 ke E5
R4. Access dengan accessType=Read dari E4 ke E11
R5. Access dengan accessType=Write dari E4 ke E10
R6. Triggering dari E5 ke E6
R7. Access dengan accessType=Read dari E5 ke E11
R8. Access dengan accessType=Write dari E5 ke E8
R9. Access dengan accessType=Write dari E5 ke E12
R10. Triggering dari E3 ke E4
R11. Access dengan accessType=Write dari E3 ke E11
R12. Access dengan accessType=Write dari E3 ke E9
R13. Triggering dari E2 ke E1
R14. Assignment dari E7 ke E1
