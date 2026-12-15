Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 2 hubungan.
Judul: Organisatie

Elemen:
E1. Grouping "Organisatie"
E2. BusinessObject "Plan"
E3. BusinessObject "Programma" (di dalam E1)
E4. BusinessObject "Kostenplaats"
E5. BusinessObject "Project" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E3 ke E2 "binnen programma"
R2. Association dengan isDirected=true dari E5 ke E4 "heeft"
