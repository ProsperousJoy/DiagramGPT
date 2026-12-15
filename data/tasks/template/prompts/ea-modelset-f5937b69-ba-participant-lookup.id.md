Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 3 elemen dan 2 hubungan.
Judul: ba-participant-lookup

Elemen:
E1. BusinessObject "CA Info Request"
E2. BusinessObject "CA Information"
E3. BusinessFunction "Competent Authority Lookup"

Hubungan:
R1. Access dengan accessType=Write dari E3 ke E2
R2. Access dengan accessType=Read dari E3 ke E1
