Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 3 elemen dan 3 hubungan.
Judul: bc-provision-publication

Elemen:
E1. BusinessInteraction "Service Offering Exchange"
E2. BusinessObject "Service Offering"
E3. BusinessFunction "Service Offering Publication"

Hubungan:
R1. Access dengan accessType=Write dari E3 ke E2
R2. Composition dari E3 ke E1
R3. Access dengan accessType=ReadWrite dari E1 ke E2
