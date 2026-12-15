Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: Bouwen en Wonen

Elemen:
E1. Grouping "Bouwen en Wonen"
E2. BusinessObject "NatuurlijkPersoon"
E3. BusinessObject "Projectleider" (di dalam E1)
E4. BusinessObject "NietNatuurlijkPersoon"
E5. BusinessObject "Projectontwikkelaar" (di dalam E1)
E6. BusinessObject "Plan" (di dalam E1)
E7. BusinessObject "Gebouw" (di dalam E1)
E8. BusinessObject "Programma"
E9. BusinessObject "Omgevingsvergunning"

Hubungan:
R1. Association dengan isDirected=true dari E6 ke E7 "Bestaat uit"
R2. Association dengan isDirected=true dari E3 ke E6 "is projectleider van"
R3. Specialization dari E3 ke E2
R4. Specialization dari E5 ke E4
R5. Association dengan isDirected=true dari E5 ke E6 "heeft"
R6. Association dengan isDirected=true dari E8 ke E6 "binnen programma"
R7. Association dengan isDirected=true dari E9 ke E6 "betrekking op"
