Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 12 hubungan.
Judul: Cargo Capability Diagram

Elemen:
E1. Capability "Cargo"
E2. Capability "Forwarding"
E3. Capability "Cargo Station Management"
E4. Capability "Cargo Management"
E5. BusinessProcess "Cargo Process"
E6. BusinessProcess "Receive Shipment from Shipper" (di dalam E5)
E7. BusinessProcess "Prepare Freight for Flight" (di dalam E5)
E8. BusinessProcess "Warehouse Activities" (di dalam E5)
E9. BusinessProcess "Operations at Origin" (di dalam E5)
E10. BusinessProcess "Receive Shipment" (di dalam E5)
E11. BusinessProcess "Arrival Activities" (di dalam E5)
E12. BusinessProcess "Operations At Destination" (di dalam E5)
E13. BusinessProcess "Departure Activities" (di dalam E5)
E14. BusinessProcess "Handover Shipment to Forwarder" (di dalam E5)

Hubungan:
R1. Composition dari E1 ke E2
R2. Composition dari E1 ke E3
R3. Composition dari E1 ke E4
R4. Realization dari E10 ke E3
R5. Realization dari E8 ke E4
R6. Realization dari E7 ke E3
R7. Realization dari E13 ke E3
R8. Realization dari E14 ke E2
R9. Realization dari E6 ke E2
R10. Realization dari E11 ke E3
R11. Realization dari E9 ke E2
R12. Realization dari E12 ke E2
