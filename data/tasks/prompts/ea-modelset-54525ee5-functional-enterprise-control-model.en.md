Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 3 relationships.
Title: Functional enterprise-control model

Elements:
E1. BusinessFunction "Enterprise: Order Processing"
E2. BusinessFunction "Enterprise: Product Cost Accounting"
E3. BusinessFunction "Enterprise: Product Shipping Admin"
E4. BusinessFunction "Control: Production Scheduling (Local)"
E5. BusinessFunction "Control: Production Control"
E6. BusinessFunction "Control: Material and Energy Control"
E7. BusinessFunction "Control: Product Inventory Control"
E8. BusinessFunction "Enterprise: Procurement"
E9. BusinessFunction "Control: Maintenance Management"
E10. BusinessFunction "Control: quality assurance"
E11. BusinessFunction "Enterprise: Marketing & Sales"
E12. BusinessFunction "Enterprise: Research, Development & Engineering"
E13. BusinessFunction "Enterprise: Customer Service"

Relationships:
R1. Flow from E11 to E10 "Standards and Customer Requirements"
R2. Flow from E12 to E5
R3. Flow from E12 to E10
