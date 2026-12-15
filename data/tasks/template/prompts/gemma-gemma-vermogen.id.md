Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 6 hubungan.
Judul: Vermogen

Elemen:
E1. Grouping "Vermogen"
E2. BusinessObject "Hypotheek" (di dalam E1)
E3. BusinessObject "Profiel"
E4. BusinessObject "Onroerend goed" (di dalam E1)
E5. BusinessObject "Vermogenscomponent" (di dalam E1)
E6. BusinessObject "Waardepeiling" (di dalam E1)
E7. BusinessObject "Bankrekening" (di dalam E1)
E8. BusinessObject "Motorvoertuig" (di dalam E1)
E9. BusinessObject "Client"

Hubungan:
R1. Specialization dari E2 ke E5 "Vermogenscomponent generaliseert Hypotheek"
R2. Specialization dari E4 ke E5 "Vermogenscomponent generaliseert Onroerend goed"
R3. Specialization dari E7 ke E5 "Vermogenscomponent generaliseert Bankrekening"
R4. Specialization dari E8 ke E5 "Vermogenscomponent generaliseert Motorvoertuig"
R5. Association dengan isDirected=true dari E3 ke E5 "bevat"
R6. Association dengan isDirected=true dari E9 ke E7 "bezit"
