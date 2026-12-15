Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 12 hubungan.
Judul: Process DC orders

Elemen:
E1. BusinessProcess "Process DC order"
E2. BusinessProcess "Register DC order" (di dalam E1)
E3. BusinessProcess "Check availability" (di dalam E1)
E4. BusinessProcess "Create production order" (di dalam E1)
E5. BusinessProcess "Create shipping order" (di dalam E1)
E6. BusinessProcess "Update DC order" (di dalam E1)
E7. BusinessProcess "Inform DCs" (di dalam E1)
E8. BusinessRole "PC"
E9. BusinessObject "Inventory data"
E10. BusinessObject "Bulk order data"
E11. BusinessObject "DC order data"
E12. Representation "EDI"
E13. BusinessObject "Production order data"
E14. BusinessObject "Distributor data"
E15. BusinessObject "Shipping order data"

Hubungan:
R1. Triggering dari E6 ke E7
R2. Access dengan accessType=Write dari E6 ke E11
R3. Triggering dari E4 ke E5
R4. Access dengan accessType=Write dari E4 ke E13
R5. Triggering dari E5 ke E6
R6. Access dengan accessType=Write dari E5 ke E15
R7. Triggering dari E2 ke E3
R8. Access dengan accessType=Write dari E2 ke E14
R9. Access dengan accessType=Write dari E2 ke E10
R10. Access dengan accessType=Write dari E3 ke E9
R11. Access dengan accessType=Write dari E3 ke E11
R12. Realization dari E12 ke E10
