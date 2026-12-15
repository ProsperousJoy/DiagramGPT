Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: Cargo Data Diagram

Elemen:
E1. BusinessObject "Freight Document"
E2. BusinessObject "Freight"
E3. BusinessObject "Unit Load Device"
E4. BusinessObject "Flight"
E5. BusinessObject "Load Document"
E6. BusinessObject "Cargo/Mail"

Hubungan:
R1. Aggregation dari E4 ke E3
R2. Aggregation dari E3 ke E2
R3. Association dari E1 ke E2
R4. Association dari E6 ke E2
R5. Aggregation dari E5 ke E6
