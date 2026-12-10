Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: 029 (X)OR Junction in insurance claim

Elemen:
E1. BusinessProcess "Pay Claim"
E2. BusinessProcess "Judge Claim"
E3. BusinessProcess "Deny Claim"
E4. OrJunction "Junction"
E5. BusinessProcess "Visit Claimant"

Hubungan:
R1. Triggering dari E2 ke E4
R2. Triggering dari E4 ke E1 "Accepted"
R3. Triggering dari E4 ke E3 "Rejected"
R4. Triggering dari E4 ke E5 "Doubted"
