Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 6 relationships.
Title: System Context

Elements:
E1. BusinessActor "3rd Party Solution"
E2. BusinessService "Customer Experience Management (Web, Mobile, Email)"
E3. BusinessActor "External User"
E4. BusinessService "Customer Information (Master Data)"
E5. BusinessService "Customer Relationship Management and Call Center Support"
E6. BusinessActor "Internal User"
E7. BusinessService "Insurance Suite"
E8. Label "acord.org Insurance Standard"
E9. BusinessActor "Mobile"
E10. BusinessService "Social Media Marketing"
E11. BusinessService "Payment"
E12. BusinessService "Web and Mobile Content Management"
E13. BusinessActor "Portals"

Relationships:
R1. Serving from E11 to E7
R2. Serving from E4 to E7
R3. Serving from E5 to E7
R4. Serving from E10 to E7
R5. Serving from E2 to E7
R6. Serving from E12 to E7
