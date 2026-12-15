Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 8 relationships.
Title: Cargo Application Diagram

Elements:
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

Relationships:
R1. Serving from E9 to E7
R2. Serving from E9 to E3
R3. Serving from E10 to E1
R4. Serving from E10 to E4
R5. Serving from E10 to E8
R6. Serving from E12 to E6
R7. Serving from E11 to E5
R8. Serving from E11 to E2
