Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 20 relationships.
Title: 2b. Create/Maintain a Conceptual Model

Elements:
E1. BusinessRole "Enterprise Architect"
E2. BusinessRole "Data Architect"
E3. BusinessRole "Business SME"
E4. BusinessObject "Industry Reference Models"
E5. Grouping "Business Architecture"
E6. BusinessProcess "Create/Maintain Conceptual Data Model"
E7. Capability "Business Capabilities" (inside E5)
E8. BusinessProcess "Harvest reference models" (inside E6)
E9. BusinessProcess "Domain Modelling" (inside E6)
E10. BusinessProcess "Create/Extend Conceptual Model" (inside E6)
E11. BusinessProcess "Identify Business Entities within a domain" (inside E6)
E12. Requirement "KPI" (inside E5)
E13. AndJunction "Junction" (inside E6)
E14. BusinessProcess "Harvest existing models & DBMS" (inside E6)
E15. BusinessProcess "Transaction Scripting" (inside E6)
E16. BusinessProcess "Business Processes" (inside E5)
E17. SystemSoftware "DBMS Catalog"
E18. BusinessObject "Conceptual Model"
E19. BusinessObject "business glossary"
E20. BusinessObject "Business Data Glossary"

Relationships:
R1. Access with accessType=ReadWrite from E6 to E20 "enriched"
R2. Triggering from E8 to E10
R3. Access with accessType=Read from E8 to E4 "extract concepts from"
R4. Triggering from E14 to E10
R5. Triggering from E14 to E8
R6. Access with accessType=ReadWrite from E10 to E18 "enriched"
R7. Triggering from E11 to E13
R8. Triggering from E13 to E8
R9. Triggering from E13 to E14
R10. Triggering from E9 to E11
R11. Triggering from E15 to E11
R12. Assignment from E3 to E6 "consulted"
R13. Association from E3 to E5 "consulted"
R14. Realization from E17 to E14 "retrieve"
R15. Realization from E5 to E19
R16. Serving from E5 to E6
R17. Access with accessType=Write from E16 to E20 "owned"
R18. Association from E19 to E20
R19. Assignment from E2 to E6 "responsible for"
R20. Assignment from E1 to E5 "primary assignment"
