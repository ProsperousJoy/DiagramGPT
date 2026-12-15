Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 9 hubungan.
Judul: Overview architecture

Elemen:
E1. BusinessRole "Data Authority"
E2. Product "Data Gateway"
E3. Product "Station Directory"
E4. BusinessRole "Train Dispatcher"
E5. Product "Data Station"
E6. BusinessService "Data Storage Service"
E7. Product "Data Train"
E8. BusinessRole "Train Owner"
E9. BusinessRole "Station Owner"

Hubungan:
R1. Association dari E5 ke E6
R2. Association dari E5 ke E7
R3. Association dari E5 ke E3
R4. Association dari E2 ke E5
R5. Association dari E1 ke E2
R6. Association dari E8 ke E7
R7. Association dari E4 ke E7 "dispatches"
R8. Association dari E4 ke E3
R9. Association dari E9 ke E5
