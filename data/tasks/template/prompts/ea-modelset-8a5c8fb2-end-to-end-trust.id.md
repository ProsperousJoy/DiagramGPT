Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 10 hubungan.
Judul: End-to-end trust

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Data Provider"
E3. ApplicationComponent "Data Consumer System"
E4. DataObject "Data Consumer's Certificate"
E5. ApplicationComponent "Data Provider System"
E6. ApplicationProcess "Seal the TOOP Data Request"
E7. DataObject "TOOP Data Request"
E8. ApplicationProcess "Verify seal of the TOOP Data Request"

Hubungan:
R1. Association dari E1 ke E4 "has been issued a"
R2. Serving dari E3 ke E1
R3. Assignment dari E3 ke E6
R4. Serving dari E5 ke E2
R5. Assignment dari E5 ke E8
R6. Association dari E4 ke E7 "used for sealing"
R7. Access dengan accessType=Write dari E6 ke E7
R8. Access dengan accessType=Read dari E6 ke E4
R9. Access dengan accessType=Read dari E8 ke E7
R10. Access dengan accessType=Read dari E8 ke E4
