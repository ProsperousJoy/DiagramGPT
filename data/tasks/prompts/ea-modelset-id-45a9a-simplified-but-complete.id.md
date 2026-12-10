Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 9 hubungan.
Judul: Simplified but complete

Elemen:
E1. group "Business layer"
E2. BusinessEvent "2 months prior to open day" (di dalam E1)
E3. BusinessProcess "Open Day Planning" (di dalam E1)
E4. BusinessProcess "Send update to subject staff" (di dalam E1)
E5. BusinessProcess "Wait for responses from academics" (di dalam E1)
E6. BusinessProcess "Print Open Day register" (di dalam E1)
E7. group "Application layer"
E8. ApplicationComponent "MS exchange" (di dalam E7)
E9. ApplicationComponent "CRM package" (di dalam E7)
E10. group "Infrastructure layer"
E11. Device "Heron server" (di dalam E10)
E12. Device "Grouse Server" (di dalam E10)
E13. Node "SDB7" (di dalam E11)
E14. Node "Roehampton_university_of_surrey_MSCRM" (di dalam E12)

Hubungan:
R1. TriggeringRelationship dari E2 ke E3
R2. TriggeringRelationship dari E3 ke E4
R3. TriggeringRelationship dari E4 ke E5
R4. TriggeringRelationship dari E5 ke E6
R5. UsedByRelationship dari E8 ke E3
R6. UsedByRelationship dari E8 ke E4
R7. UsedByRelationship dari E9 ke E6
R8. UsedByRelationship dari E14 ke E9
R9. UsedByRelationship dari E13 ke E8
