Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 11 hubungan.
Judul: Data Notification - Functional View

Elemen:
E1. BusinessEvent "Data Changed at DP"
E2. BusinessEvent "Data Change Notified at DC"
E3. BusinessInteraction "Notify Data Change"
E4. BusinessProcess "Look up Subscribers" (di dalam E3)
E5. BusinessInteraction "Transform to DC Data" (di dalam E3)
E6. BusinessInteraction "Notify Subscribers" (di dalam E3)
E7. BusinessInteraction "Publish Data Change" (di dalam E3)
E8. BusinessFunction "Cross-Border Evidence Provision"
E9. BusinessFunction "Evidence Event Management"
E10. BusinessFunction "Evidence Semantics Management"
E11. BusinessFunction "Cross-Border Evidence Exchange"
E12. BusinessFunction "Evidence Notification" (di dalam E8)
E13. BusinessFunction "Notification Management" (di dalam E9)
E14. BusinessFunction "Subscription Management" (di dalam E9)
E15. BusinessFunction "Evidence Semantics Mapping" (di dalam E10)
E16. BusinessRole "Data Provider"

Hubungan:
R1. Flow dari E5 ke E6
R2. Flow dari E4 ke E5
R3. Triggering dari E6 ke E2
R4. Flow dari E7 ke E4
R5. Serving dari E11 ke E6
R6. Assignment dari E16 ke E8
R7. Triggering dari E1 ke E7
R8. Serving dari E13 ke E7
R9. Serving dari E14 ke E4
R10. Serving dari E15 ke E5
R11. Serving dari E12 ke E7
