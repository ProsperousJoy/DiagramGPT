Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Policy Based Access Control globaal

Elemen:
E1. ApplicationComponent "Identity Provider"
E2. Label "Authenticatie"
E3. Label "Toegangs controle"
E4. Label "Gebruiker interactie"
E5. Label "Data ontsluiting"
E6. BusinessActor "Gebruiker"
E7. ApplicationComponent "Informatiesysteem A"
E8. ApplicationComponent "API Gateway"
E9. ApplicationComponent "Informatiesysteem B"
E10. ApplicationInterface "API" (di dalam E9)
E11. ApplicationComponent "Policy Engine"
E12. Label "Autorisatie"

Hubungan:
R1. Flow dari E6 ke E7 "1"
R2. Flow dari E7 ke E6 "10"
R3. Flow dari E7 ke E8 "2"
R4. Flow dari E9 ke E8 "8"
R5. Flow dari E8 ke E7 "9"
R6. Flow dari E8 ke E1 "3"
R7. Flow dari E8 ke E11 "5"
R8. Flow dari E8 ke E10 "7"
R9. Flow dari E11 ke E8 "6"
R10. Flow dari E1 ke E8 "4"
