Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 9 relationships.
Title: Cargo Activity Map

Elements:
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

Relationships:
R1. Serving from E6 to E3
R2. Serving from E6 to E1
R3. Serving from E13 to E12
R4. Serving from E8 to E5
R5. Serving from E8 to E2
R6. Serving from E15 to E10
R7. Serving from E16 to E11
R8. Serving from E7 to E4
R9. Serving from E14 to E9
