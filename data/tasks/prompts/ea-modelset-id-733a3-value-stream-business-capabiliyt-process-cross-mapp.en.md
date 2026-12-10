Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 18 relationships.
Title: Value Stream - Business Capabiliyt - Process Cross Mapping Meta-Model

Elements:
E1. Label (no label)
E2. Label (no label)
E3. Driver "Driver"
E4. ValueStream "Acquire Loan"
E5. BusinessActor "Triggering Stakeholder"
E6. CourseOfAction "Value Proposition"
E7. ValueStream "1. Find Financial Solutions"
E8. ValueStream "2. Receive Calculation(s)"
E9. ValueStream "3. Receive Quote"
E10. ValueStream "4. Receive Credit"
E11. ValueStream "5. Deliver Asset"
E12. Label "Value Stream Stage"
E13. Capability "L3 Offer Negotiation"
E14. Capability "L3 Quote"
E15. Capability "L2 Document Generation"
E16. BusinessProcess "L2 Selling"
E17. BusinessProcess "L1 Marketing & Sales"

Relationships:
R1. Composition from E4 to E11
R2. Composition from E4 to E7
R3. Composition from E4 to E8
R4. Composition from E4 to E10
R5. Composition from E4 to E9
R6. Influence from E4 to E3
R7. Realization from E4 to E6
R8. Serving from E13 to E9
R9. Serving from E14 to E9
R10. Serving from E15 to E9
R11. Composition from E17 to E16
R12. Realization from E16 to E14
R13. Triggering from E8 to E9
R14. Triggering from E9 to E10
R15. Triggering from E10 to E11
R16. Triggering from E7 to E8
R17. Line from E12 to E11
R18. Association with isDirected=true from E5 to E4
