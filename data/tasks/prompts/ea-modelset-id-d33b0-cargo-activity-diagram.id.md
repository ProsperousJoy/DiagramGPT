Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 23 hubungan.
Judul: Cargo Activity Diagram

Elemen:
E1. BusinessActor "Shipper"
E2. BusinessActor "Forwarder"
E3. BusinessProcess "Operations At Destination" (di dalam E2)
E4. BusinessProcess "Receive Shipment from Shipper" (di dalam E2)
E5. BusinessProcess "Operations at Origin" (di dalam E2)
E6. BusinessProcess "Handover Shipment to Forwarder" (di dalam E2)
E7. BusinessActor "Airline"
E8. Artifact "MAWB" (di dalam E7)
E9. DataObject "Freight-On-Hand" (di dalam E7)
E10. DataObject "Ready-For-Carriage" (di dalam E7)
E11. DataObject "Flight Manifest" (di dalam E7)
E12. Artifact "HAWB" (di dalam E7)
E13. DataObject "NFD" (di dalam E7)
E14. BusinessProcess "Receive Shipment" (di dalam E7)
E15. BusinessProcess "Warehouse Activities" (di dalam E7)
E16. BusinessProcess "Prepare Freight for Flight" (di dalam E7)
E17. BusinessProcess "Departure Activities" (di dalam E7)
E18. BusinessProcess "Arrival Activities" (di dalam E7)
E19. DataObject "AWD" (di dalam E7)
E20. DataObject "Freight-Blocking-List" (di dalam E7)
E21. DataObject "ULD Manifest Message" (di dalam E7)

Hubungan:
R1. Triggering dari E4 ke E5
R2. Triggering dari E5 ke E14
R3. Triggering dari E6 ke E3
R4. Triggering dari E14 ke E15
R5. Access dengan accessType=Write dari E14 ke E12
R6. Access dengan accessType=Write dari E14 ke E8
R7. Triggering dari E15 ke E16
R8. Access dengan accessType=Write dari E15 ke E9
R9. Access dengan accessType=Write dari E15 ke E20
R10. Triggering dari E16 ke E17
R11. Access dengan accessType=Write dari E16 ke E21
R12. Access dengan accessType=Write dari E16 ke E10
R13. Access dengan accessType=Read dari E16 ke E9
R14. Access dengan accessType=Read dari E16 ke E20
R15. Triggering dari E17 ke E18
R16. Access dengan accessType=Write dari E17 ke E11
R17. Access dengan accessType=Read dari E17 ke E10
R18. Access dengan accessType=Read dari E17 ke E21
R19. Triggering dari E18 ke E6
R20. Access dengan accessType=Write dari E18 ke E13
R21. Access dengan accessType=Write dari E18 ke E19
R22. Access dengan accessType=Read dari E18 ke E11
R23. Assignment dari E1 ke E4
