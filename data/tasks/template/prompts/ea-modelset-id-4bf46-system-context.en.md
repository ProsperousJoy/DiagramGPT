Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 6 relationships.
Title: System Context

Elements:
E1. BusinessActor "Mobile"
E2. BusinessActor "Customer Service"
E3. BusinessService "Customer Information (Master Data)"
E4. BusinessService "Price"
E5. BusinessActor "Portals"
E6. BusinessActor "Internal User"
E7. BusinessService "Order"
E8. BusinessService "eCommerce"
E9. BusinessService "Product Information"
E10. BusinessActor "External User"
E11. BusinessService "Payment"
E12. BusinessService "Inventory Status"
E13. BusinessService "Fraud"
E14. BusinessService "Business Intelligence"
E15. Label "ARTS Retail Standards"

Relationships:
R1. Serving from E9 to E8
R2. Serving from E11 to E8
R3. Serving from E3 to E8
R4. Serving from E4 to E8
R5. Serving from E12 to E8
R6. Serving from E7 to E8
