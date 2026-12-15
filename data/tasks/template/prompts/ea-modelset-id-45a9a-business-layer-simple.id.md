Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: Business layer, simple

Elemen:
E1. group "Business layer"
E2. BusinessEvent "2 months prior to open day" (di dalam E1)
E3. BusinessProcess "Open Day Planning" (di dalam E1)
E4. BusinessProcess "Send update to subject staff" (di dalam E1)
E5. BusinessProcess "Wait for responses from academics" (di dalam E1)
E6. BusinessProcess "Print Open Day register" (di dalam E1)

Hubungan:
R1. TriggeringRelationship dari E2 ke E3
R2. TriggeringRelationship dari E3 ke E4
R3. TriggeringRelationship dari E4 ke E5
R4. TriggeringRelationship dari E5 ke E6
