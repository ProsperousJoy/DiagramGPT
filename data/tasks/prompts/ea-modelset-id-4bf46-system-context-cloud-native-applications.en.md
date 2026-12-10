Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 13 relationships.
Title: System Context: Cloud Native Applications

Elements:
E1. BusinessActor "Customer"
E2. Requirement "10,000 Concurrent Users"
E3. Requirement "Sub-second Response Time"
E4. Requirement "Availability SLA mismatch"
E5. Location "Hybrid Cloud"
E6. Location "Other Provider Cloud"
E7. TechnologyService "Cloud Native Application"
E8. BusinessService "Payment Service"
E9. BusinessService "Cloud Delivery Service" (inside E6)
E10. Requirement "Internet"
E11. Constraint "Offline Process"
E12. Location "Private Cloud"
E13. Requirement "Available 24/7"
E14. BusinessService "ERP"
E15. Constraint "Secure Connection"

Relationships:
R1. Serving from E9 to E7
R2. Serving from E7 to E1
R3. Association from E2 to E1
R4. Association from E4 to E6
R5. Association from E11 to E9
R6. Association from E13 to E5
R7. Association from E1 to E3
R8. Association from E3 to E7
R9. Association from E10 to E8
R10. Association from E10 to E6
R11. Association from E15 to E12
R12. Serving from E14 to E7
R13. Serving from E8 to E7
