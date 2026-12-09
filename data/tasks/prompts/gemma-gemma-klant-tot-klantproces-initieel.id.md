Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 7 hubungan.
Judul: Klant-tot-klantproces - initieel

Elemen:
E1. Container "Klant"
E2. BusinessProcess "Voorbereiden" (di dalam E1)
E3. BusinessProcess "Invullen aanvraag-formulier" (di dalam E1)
E4. BusinessProcess "Verzamelen stukken" (di dalam E1)
E5. BusinessProcess "Indienen aanvraag" (di dalam E1)
E6. BusinessProcess "Vervolg" (di dalam E1)
E7. Container "Gemeente"
E8. BusinessProcess "Intake" (di dalam E7)
E9. BusinessProcess "..." (di dalam E7)
E10. BusinessProcess "Leveren" (di dalam E7)

Hubungan:
R1. Triggering dari E2 ke E3
R2. Triggering dari E3 ke E4
R3. Triggering dari E4 ke E5
R4. Triggering dari E5 ke E8
R5. Triggering dari E8 ke E9
R6. Triggering dari E9 ke E10
R7. Triggering dari E10 ke E6
