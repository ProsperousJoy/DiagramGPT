Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 9 hubungan.
Judul: Cargo Activity Map

Elemen:
E1. BusinessProcess "Handover Shipment to Forwarder"
E2. BusinessProcess "Operations at Origin"
E3. BusinessProcess "Receive Shipment from Shipper"
E4. BusinessProcess "Arrival Activities"
E5. BusinessProcess "Operations At Destination"
E6. BusinessService "Handover Shipment"
E7. BusinessService "Cargo Arrival Activities"
E8. BusinessService "Cargo Network and Scheduling"
E9. BusinessProcess "Warehouse Activities"
E10. BusinessProcess "Prepare Freight for Flight"
E11. BusinessProcess "Departure Activities"
E12. BusinessProcess "Receive Shipment"
E13. BusinessService "Receive Shipment"
E14. BusinessService "Warehouse Activities"
E15. BusinessService "Prepare Freight to Flight"
E16. BusinessService "Cargo Departure Activities"

Hubungan:
R1. Serving dari E6 ke E3
R2. Serving dari E6 ke E1
R3. Serving dari E13 ke E12
R4. Serving dari E8 ke E5
R5. Serving dari E8 ke E2
R6. Serving dari E15 ke E10
R7. Serving dari E16 ke E11
R8. Serving dari E7 ke E4
R9. Serving dari E14 ke E9
