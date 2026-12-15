Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 15 hubungan.
Judul: Customer & Loyalty Activity Diagram

Elemen:
E1. Artifact "Direct Communication Statistics"
E2. Artifact "Customer Surveys Results"
E3. Artifact "Social Media Data"
E4. Artifact "Customer Relationships Data"
E5. Artifact "After Sales Guidelines"
E6. BusinessProcess "Marketing & Customer Care"
E7. BusinessProcess "Customer Communications" (di dalam E6)
E8. BusinessProcess "Feedback & Compliant Management" (di dalam E6)
E9. BusinessProcess "Customer Profile Management" (di dalam E6)
E10. BusinessProcess "Loyalty Programs" (di dalam E6)
E11. BusinessProcess "Direct Marketing" (di dalam E6)
E12. Artifact "Customer Feedback"
E13. Artifact "Summarized Customer Data"
E14. Artifact "Loyalty Accounts"
E15. Artifact "Marketing Campaigns Data"
E16. Artifact "Direct Marketing Guidelines"

Hubungan:
R1. Triggering dari E7 ke E8
R2. Access dengan accessType=Read dari E7 ke E1
R3. Access dengan accessType=Read dari E7 ke E3
R4. Access dengan accessType=Write dari E7 ke E12
R5. Triggering dari E8 ke E9
R6. Access dengan accessType=Read dari E8 ke E5
R7. Access dengan accessType=Read dari E8 ke E2
R8. Access dengan accessType=Write dari E8 ke E13
R9. Triggering dari E9 ke E10
R10. Access dengan accessType=Read dari E9 ke E4
R11. Access dengan accessType=Write dari E9 ke E14
R12. Access dengan accessType=Read dari E10 ke E15
R13. Access dengan accessType=Write dari E10 ke E15
R14. Access dengan accessType=Write dari E10 ke E16
R15. Triggering dari E10 ke E11
