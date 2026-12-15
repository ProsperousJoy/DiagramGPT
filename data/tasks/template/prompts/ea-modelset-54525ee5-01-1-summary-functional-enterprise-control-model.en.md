Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 13 relationships.
Title: 01-1. Summary functional enterprise-control model

Elements:
E1. BusinessFunction "Enterprise: Business Planning & Logistics business functions"
E2. BusinessFunction "Control: Manufacturing Operations & Control business functions"
E3. BusinessInterface "Enterprise-control functional interface"
E4. BusinessService "Enterprise functional integration"
E5. BusinessService "Control functional integration"
E6. ApplicationInterface "Enterprise-control application interface"
E7. ApplicationFunction "Enterprise application functions"
E8. ApplicationService "Enterprise application integration"
E9. ApplicationService "Control application Integration"
E10. ApplicationFunction "Control application functions"

Relationships:
R1. Serving from E8 to E7
R2. Serving from E8 to E4
R3. Serving from E9 to E5
R4. Serving from E9 to E10
R5. Serving from E6 to E3
R6. Serving from E6 to E8
R7. Serving from E6 to E9
R8. Serving from E7 to E1
R9. Serving from E10 to E2
R10. Serving from E4 to E3
R11. Serving from E4 to E1
R12. Serving from E5 to E3
R13. Serving from E5 to E2
