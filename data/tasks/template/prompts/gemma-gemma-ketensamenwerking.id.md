Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 12 hubungan.
Judul: Ketensamenwerking

Elemen:
E1. BusinessRole "Verantwoordelijke organisatie 1"
E2. BusinessRole "Verantwoordelijke organisatie 2"
E3. BusinessProcess "Bedrijfsproces 1"
E4. BusinessInteraction "Ketensamenwerking"
E5. BusinessProcess "Bedrijfsproces 2"
E6. BusinessProcess "Deelproces 1B"
E7. BusinessProcess "Deelproces 1C"
E8. BusinessProcess "Deelproces 1A"
E9. BusinessRole "Uitvoerende organisatie 1"
E10. BusinessRole "Uitvoerende organisatie 2"

Hubungan:
R1. Serving dari E3 ke E4
R2. Serving dari E5 ke E4
R3. Assignment dari E1 ke E3
R4. Assignment dari E2 ke E5
R5. Aggregation dari E3 ke E8
R6. Aggregation dari E3 ke E6
R7. Aggregation dari E3 ke E7
R8. Assignment dari E9 ke E3
R9. Assignment dari E10 ke E5
R10. Assignment dari E9 ke E8
R11. Assignment dari E9 ke E6
R12. Assignment dari E10 ke E7
