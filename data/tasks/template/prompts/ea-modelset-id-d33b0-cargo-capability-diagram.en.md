Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 12 relationships.
Title: Cargo Capability Diagram

Elements:
E1. Capability "Cargo"
E2. Capability "Forwarding"
E3. Capability "Cargo Station Management"
E4. Capability "Cargo Management"
E5. BusinessProcess "Cargo Process"
E6. BusinessProcess "Receive Shipment from Shipper" (inside E5)
E7. BusinessProcess "Prepare Freight for Flight" (inside E5)
E8. BusinessProcess "Warehouse Activities" (inside E5)
E9. BusinessProcess "Operations at Origin" (inside E5)
E10. BusinessProcess "Receive Shipment" (inside E5)
E11. BusinessProcess "Arrival Activities" (inside E5)
E12. BusinessProcess "Operations At Destination" (inside E5)
E13. BusinessProcess "Departure Activities" (inside E5)
E14. BusinessProcess "Handover Shipment to Forwarder" (inside E5)

Relationships:
R1. Composition from E1 to E2
R2. Composition from E1 to E3
R3. Composition from E1 to E4
R4. Realization from E10 to E3
R5. Realization from E8 to E4
R6. Realization from E7 to E3
R7. Realization from E13 to E3
R8. Realization from E14 to E2
R9. Realization from E6 to E2
R10. Realization from E11 to E3
R11. Realization from E9 to E2
R12. Realization from E12 to E2
