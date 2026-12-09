Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: Value Stream Realization (Baseline)

Elemen:
E1. ValueStream "Acquire Insurance Product"
E2. ValueStream "Develop Products" (di dalam E1)
E3. ValueStream "Market and Sell Products" (di dalam E1)
E4. ValueStream "Manage Policies and Claims" (di dalam E1)
E5. ValueStream "Serve Customers" (di dalam E1)
E6. AndJunction "Junction (7)"
E7. BusinessProcess "Calculate Insurance Premium"
E8. BusinessProcess "Issue New Policy"
E9. BusinessProcess "Handle Claim"

Hubungan:
R1. Realization dari E9 ke E6
R2. Realization dari E6 ke E4
R3. Realization dari E8 ke E6
R4. Flow dari E4 ke E5
R5. Flow dari E2 ke E3
R6. Flow dari E3 ke E4
R7. Realization dari E7 ke E6
