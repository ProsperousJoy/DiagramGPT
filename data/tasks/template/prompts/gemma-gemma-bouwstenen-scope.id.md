Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 8 hubungan.
Judul: Bouwstenen-scope

Elemen:
E1. BusinessProcess "Bedrijfsproces"
E2. Container "Bouwsteen 1"
E3. Container "Bouwsteen 2"
E4. Container "Bouwsteen 3"
E5. BusinessService "Deelservice 1" (di dalam E2)
E6. BusinessService "Deelservice 2" (di dalam E3)
E7. BusinessService "Deelservice 3" (di dalam E4)
E8. BusinessProcess "Deelproces" (di dalam E2)
E9. BusinessObject "Bedrijfsobject" (di dalam E2)
E10. ApplicationService "Applicatie-service" (di dalam E2)
E11. DataObject "Gegevens-object" (di dalam E2)

Hubungan:
R1. Serving dari E10 ke E8
R2. Access dengan accessType=Write dari E10 ke E11
R3. Realization dari E11 ke E9
R4. Access dengan accessType=Write dari E8 ke E9
R5. Realization dari E8 ke E5
R6. Serving dari E5 ke E1
R7. Serving dari E6 ke E1
R8. Serving dari E7 ke E1
