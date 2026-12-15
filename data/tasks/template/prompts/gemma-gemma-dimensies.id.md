Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: Dimensies

Elemen:
E1. Grouping "Dimensies"
E2. BusinessObject "Hoofdstuk"
E3. BusinessObject "Begroting"
E4. BusinessObject "Periode" (di dalam E1)
E5. BusinessObject "Archief"
E6. BusinessObject "Archiefstuk"

Hubungan:
R1. Association dengan isDirected=true dari E2 ke E4 "binnen"
R2. Association dengan isDirected=true dari E3 ke E4 "valt binnen"
R3. Association dengan isDirected=true dari E5 ke E4 "stamt uit"
R4. Association dengan isDirected=true dari E6 ke E4 "stamt uit"
