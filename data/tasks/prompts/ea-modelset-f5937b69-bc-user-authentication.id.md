Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 3 elemen dan 2 hubungan.
Judul: bc-user-authentication

Elemen:
E1. BusinessInteraction "Identity Exchange"
E2. BusinessObject "User Identity"
E3. BusinessFunction "User Authentication"

Hubungan:
R1. Access dengan accessType=Write dari E3 ke E2
R2. Access dengan accessType=Write dari E1 ke E2
