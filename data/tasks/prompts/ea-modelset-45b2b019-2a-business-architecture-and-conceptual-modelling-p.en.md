Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 14 relationships.
Title: 2a. Business architecture and Conceptual Modelling process

Elements:
E1. BusinessRole "Business SME"
E2. CourseOfAction "Business Strategy"
E3. Grouping "Business Architecture"
E4. BusinessProcess "business context"
E5. BusinessProcess "Business Capability Modelling" (inside E3)
E6. Capability "Business Capabilities"
E7. BusinessProcess "Create/Maintain Conceptual Data Model"
E8. Requirement "KPI"
E9. BusinessProcess "Business Process Modelling" (inside E3)
E10. BusinessObject "Conceptual Model"
E11. BusinessObject "Industry Reference Models"
E12. SystemSoftware "DBMS Catalog"
E13. BusinessObject "business glossary"
E14. BusinessObject "Business Data Glossary"

Relationships:
R1. Access with accessType=ReadWrite from E7 to E14 "enriched"
R2. Association from E7 to E10
R3. Access with accessType=Read from E7 to E11
R4. Association from E7 to E12
R5. Assignment from E1 to E7 "consulted"
R6. Association from E1 to E3 "consulted"
R7. Realization from E3 to E13
R8. Serving from E3 to E7
R9. Serving from E5 to E9
R10. Association from E5 to E6
R11. Serving from E4 to E3
R12. Association from E13 to E14
R13. Association from E2 to E4
R14. Association from E8 to E9
