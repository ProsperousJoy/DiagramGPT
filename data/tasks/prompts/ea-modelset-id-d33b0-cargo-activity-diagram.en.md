Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 23 relationships.
Title: Cargo Activity Diagram

Elements:
E1. BusinessActor "Shipper"
E2. BusinessActor "Forwarder"
E3. BusinessProcess "Operations At Destination" (inside E2)
E4. BusinessProcess "Receive Shipment from Shipper" (inside E2)
E5. BusinessProcess "Operations at Origin" (inside E2)
E6. BusinessProcess "Handover Shipment to Forwarder" (inside E2)
E7. BusinessActor "Airline"
E8. Artifact "MAWB" (inside E7)
E9. DataObject "Freight-On-Hand" (inside E7)
E10. DataObject "Ready-For-Carriage" (inside E7)
E11. DataObject "Flight Manifest" (inside E7)
E12. Artifact "HAWB" (inside E7)
E13. DataObject "NFD" (inside E7)
E14. BusinessProcess "Receive Shipment" (inside E7)
E15. BusinessProcess "Warehouse Activities" (inside E7)
E16. BusinessProcess "Prepare Freight for Flight" (inside E7)
E17. BusinessProcess "Departure Activities" (inside E7)
E18. BusinessProcess "Arrival Activities" (inside E7)
E19. DataObject "AWD" (inside E7)
E20. DataObject "Freight-Blocking-List" (inside E7)
E21. DataObject "ULD Manifest Message" (inside E7)

Relationships:
R1. Triggering from E4 to E5
R2. Triggering from E5 to E14
R3. Triggering from E6 to E3
R4. Triggering from E14 to E15
R5. Access with accessType=Write from E14 to E12
R6. Access with accessType=Write from E14 to E8
R7. Triggering from E15 to E16
R8. Access with accessType=Write from E15 to E9
R9. Access with accessType=Write from E15 to E20
R10. Triggering from E16 to E17
R11. Access with accessType=Write from E16 to E21
R12. Access with accessType=Write from E16 to E10
R13. Access with accessType=Read from E16 to E9
R14. Access with accessType=Read from E16 to E20
R15. Triggering from E17 to E18
R16. Access with accessType=Write from E17 to E11
R17. Access with accessType=Read from E17 to E10
R18. Access with accessType=Read from E17 to E21
R19. Triggering from E18 to E6
R20. Access with accessType=Write from E18 to E13
R21. Access with accessType=Write from E18 to E19
R22. Access with accessType=Read from E18 to E11
R23. Assignment from E1 to E4
