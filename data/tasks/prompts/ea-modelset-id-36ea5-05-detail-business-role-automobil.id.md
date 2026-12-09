Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 4 hubungan.
Judul: 05. Detail business role Automobil

Elemen:
E1. BusinessRole "Automobil"
E2. Product "Evidence servisní a provozní historie"
E3. BusinessService "Evidence provozních údajů" (di dalam E2)
E4. BusinessFunction "Evidování servisní a provozní historie"
E5. BusinessFunction "Zapisování provozních údajů" (di dalam E4)
E6. BusinessObject "Servisní a provozní historie"
E7. BusinessObject "Provozní údaje"

Hubungan:
R1. Aggregation dari E6 ke E7
R2. Serving dari E3 ke E1
R3. Access dengan accessType=Write dari E4 ke E6
R4. Realization dari E5 ke E3
