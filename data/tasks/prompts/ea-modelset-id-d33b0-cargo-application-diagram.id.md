Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 8 hubungan.
Judul: Cargo Application Diagram

Elemen:
E1. BusinessService "Prepare Freight to Flight"
E2. BusinessService "Cargo Strategy and Product Development"
E3. BusinessService "Receive Shipment"
E4. BusinessService "Cargo Departure Activities"
E5. BusinessService "Cargo Network and Scheduling"
E6. BusinessService "Warehouse Activities"
E7. BusinessService "Handover Shipment"
E8. BusinessService "Cargo Arrival Activities"
E9. ApplicationService "Cargo Forwarding System"
E10. ApplicationService "Cargo Control System"
E11. ApplicationService "Cargo Management System"
E12. ApplicationService "Warehouse Management System"

Hubungan:
R1. Serving dari E9 ke E7
R2. Serving dari E9 ke E3
R3. Serving dari E10 ke E1
R4. Serving dari E10 ke E4
R5. Serving dari E10 ke E8
R6. Serving dari E12 ke E6
R7. Serving dari E11 ke E5
R8. Serving dari E11 ke E2
