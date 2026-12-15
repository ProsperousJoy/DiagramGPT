Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 2 hubungan.
Judul: Role Model

Elemen:
E1. BusinessRole "DAE Governor"
E2. BusinessRole "Data Consumer"
E3. BusinessRole "Data Provider"
E4. BusinessObject "Data"
E5. BusinessRole "Authoritative Data Source"
E6. BusinessRole "Deputy Data Subject"
E7. BusinessRole "Data Subject"

Hubungan:
R1. Serving dari E3 ke E2 "Provides Data"
R2. Serving dari E6 ke E7 "Acts on Behalf"
