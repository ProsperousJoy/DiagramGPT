Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 13 relationships.
Title: Prior to Starting

Elements:
E1. Principle "Government of Canada Digital Standards"
E2. Grouping "Architecture Review"
E3. BusinessService "Reviewing Digital Initiatives" (inside E2)
E4. BusinessInterface "Architecture Review Boards" (inside E2)
E5. Principle "Directive on Management of Information Technology"
E6. Driver "Mandatory Procedures for Enterprise Architecture Assessment"
E7. BusinessObject "Assessment framework" (inside E2)
E8. BusinessProcess "Review Architecture" (inside E2)
E9. BusinessRole "Architects" (inside E2)
E10. Goal "Ensure departmental alignment"
E11. BusinessActor "Business Actor" (inside E2)
E12. BusinessObject "Concept Case"
E13. BusinessActor "OGD Architecture Review Boards (ARB)" (inside E11)
E14. BusinessObject "Business Requirement"
E15. Goal "Ensure the GC acts as a single enterprise"
E16. BusinessActor "Government of Canada Enterprise ARB" (inside E11)

Relationships:
R1. Realization from E2 to E10 "Realizes"
R2. Realization from E2 to E15 "Realizes"
R3. Realization from E8 to E3 "Realizes"
R4. Access with accessType=Write from E8 to E7 "Accesses"
R5. Composition from E9 to E4 "Composed"
R6. Assignment from E9 to E8 "Assigned"
R7. Assignment from E11 to E9 "Assigned"
R8. Assignment from E4 to E3
R9. Association from E1 to E2 "Associated"
R10. Influence from E6 to E10
R11. Association from E6 to E2 "Associated"
R12. Influence from E6 to E15
R13. Association from E5 to E6 "Associated"
