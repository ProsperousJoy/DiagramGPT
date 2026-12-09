Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Revenue Management & Pricing Capability Diagram

Elemen:
E1. Capability "Revenue Management & Pricing"
E2. Capability "Forecast & Optimization"
E3. Capability "Group Bookings"
E4. Capability "Availability Management"
E5. Capability "Pricing"
E6. BusinessProcess "Revenue Management & Pricing Process"
E7. BusinessProcess "Govern Capacity" (di dalam E6)
E8. BusinessProcess "Secure Revenue Integrity" (di dalam E6)
E9. BusinessProcess "Define Strategy, Objectives & Methods" (di dalam E6)
E10. BusinessProcess "Analyze Market & Define Tactics" (di dalam E6)
E11. BusinessProcess "Create Proposal" (di dalam E6)
E12. BusinessProcess "Govern Proposal" (di dalam E6)

Hubungan:
R1. Realization dari E6 ke E1
R2. Triggering dari E9 ke E10
R3. Triggering dari E10 ke E11
R4. Triggering dari E11 ke E12
R5. Triggering dari E12 ke E7
R6. Triggering dari E7 ke E8
R7. Composition dari E1 ke E3
R8. Composition dari E1 ke E4
R9. Composition dari E1 ke E5
R10. Composition dari E1 ke E2
