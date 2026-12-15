Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: Economie

Elemen:
E1. Grouping "Economie"
E2. BusinessObject "Werkgelegenheid" (di dalam E1)
E3. BusinessObject "Vestiging"
E4. BusinessObject "Hotel" (di dalam E1)
E5. BusinessObject "Hotelbezoek" (di dalam E1)
E6. BusinessObject "Verkooppunt" (di dalam E1)

Hubungan:
R1. Specialization dari E4 ke E3
R2. Association dengan isDirected=true dari E4 ke E5 "heeft"
R3. Specialization dari E6 ke E3
R4. Association dengan isDirected=true dari E3 ke E2 "heeft"
