Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 10 relationships.
Title: TB04 Target IT Architecture

Elements:
E1. BusinessFunction "Service Desk"
E2. BusinessFunction "Customer Support"
E3. BusinessFunction "Application Support"
E4. BusinessFunction "Mobile Engineering"
E5. BusinessFunction "Remote Infrastructure Support"
E6. ApplicationComponent "Service Desk Application"
E7. ApplicationInterface "Interface"
E8. BusinessProcess "Incident Management"
E9. BusinessProcess "Problem Management"
E10. BusinessProcess "Service Change Management"
E11. ApplicationComponent "Monitoring System"

Relationships:
R1. Serving from E6 to E1
R2. Serving from E6 to E2
R3. Serving from E6 to E3
R4. Serving from E6 to E4
R5. Serving from E6 to E5
R6. Association from E6 to E7
R7. Realization from E6 to E10
R8. Realization from E6 to E9
R9. Realization from E6 to E8
R10. Association from E7 to E11
