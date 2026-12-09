Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 15 hubungan.
Judul: Network & Alliances Capability Diagram

Elemen:
E1. Capability "Network & Alliances"
E2. Capability "Co-operations & Alliances"
E3. Capability "Network Data Analysis"
E4. Capability "Fleet Planning"
E5. Capability "Network Management"
E6. Capability "Scheduling Codeshare"
E7. BusinessProcess "Network & Fleet Planning Process"
E8. BusinessProcess "Network & Fleet Planning" (di dalam E7)
E9. BusinessProcess "Network Management" (di dalam E7)
E10. BusinessProcess "Network & Fleet Operations" (di dalam E7)
E11. BusinessProcess "Network Data Analysis" (di dalam E7)
E12. BusinessProcess "Scheduling Codeshare" (di dalam E7)

Hubungan:
R1. Realization dari E7 ke E1
R2. Triggering dari E8 ke E9
R3. Realization dari E8 ke E4
R4. Triggering dari E9 ke E10
R5. Realization dari E9 ke E5
R6. Triggering dari E10 ke E11
R7. Realization dari E10 ke E2
R8. Triggering dari E11 ke E12
R9. Realization dari E11 ke E3
R10. Realization dari E12 ke E6
R11. Composition dari E1 ke E6
R12. Composition dari E1 ke E3
R13. Composition dari E1 ke E2
R14. Composition dari E1 ke E4
R15. Composition dari E1 ke E5
