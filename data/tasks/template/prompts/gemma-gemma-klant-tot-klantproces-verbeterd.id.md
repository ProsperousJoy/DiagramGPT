Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 7 hubungan.
Judul: Klant-tot-klantproces - verbeterd

Elemen:
E1. Container "Klant"
E2. BusinessProcess "Voorbereiden" (di dalam E1)
E3. BusinessProcess "Invullen aanvraag-formulier" (di dalam E1)
E4. BusinessProcess "Indienen aanvraag" (di dalam E1)
E5. BusinessProcess "Vervolg" (di dalam E1)
E6. Container "Gemeente"
E7. BusinessProcess "Intake" (di dalam E6)
E8. BusinessProcess "Verzamelen stukken" (di dalam E6)
E9. BusinessProcess "..." (di dalam E6)
E10. BusinessProcess "Leveren" (di dalam E6)

Hubungan:
R1. Triggering dari E2 ke E3
R2. Triggering dari E3 ke E4
R3. Triggering dari E4 ke E7
R4. Triggering dari E7 ke E8
R5. Triggering dari E9 ke E10
R6. Triggering dari E10 ke E5
R7. Triggering dari E8 ke E9
