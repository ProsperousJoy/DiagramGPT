Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 6 relationships.
Title: Digital Customer Intimacy Next Stage

Elements:
E1. Capability "Data-Driven Insurance"
E2. Capability "Digital Customer Management"
E3. Plateau "Target: CRM, Back Office and Data Warehouse Operational"
E4. AndJunction "Junction (2)"
E5. WorkPackage "Project: Data Warehousing and BI"
E6. WorkPackage "Project: Back Office System Integration"
E7. WorkPackage "Project: CRM System Integration"

Relationships:
R1. Realization from E5 to E4
R2. Realization from E7 to E4
R3. Realization from E6 to E4
R4. Realization from E4 to E3
R5. Realization from E3 to E1
R6. Realization from E3 to E2
