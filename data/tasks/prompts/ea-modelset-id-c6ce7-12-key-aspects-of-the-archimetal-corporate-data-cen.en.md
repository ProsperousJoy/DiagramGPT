Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 7 relationships.
Title: 12 Key Aspects of the ArchiMetal Corporate Data Center Infrastructure

Elements:
E1. TechnologyService "Database Service"
E2. TechnologyService "Language Service"
E3. TechnologyService "Messaging Service"
E4. TechnologyService "Network Service"
E5. Node "Mainframe"
E6. Node "Distributed Servers"
E7. TechnologyFunction "Authentication & Authorization"
E8. Node "Partition 1" (inside E5)
E9. Node "Partition 2" (inside E5)
E10. SystemSoftware "DBMS - Distributed Servers" (inside E6)
E11. SystemSoftware "DBMS - Partition 2" (inside E9)
E12. SystemSoftware "DBMS - Partition 1" (inside E8)
E13. SystemSoftware "Operating System - Distribution System" (inside E6)
E14. CommunicationNetwork "LAN"
E15. SystemSoftware "Message Queue - Partition 1" (inside E8)
E16. SystemSoftware "Message Queue - Partition 2" (inside E9)
E17. Device "Hardware Device - Partition 1" (inside E8)
E18. Device "Hardware Device - Partition 2" (inside E9)

Relationships:
R1. Association from E14 to E5
R2. Association from E14 to E6
R3. Realization from E5 to E3
R4. Realization from E5 to E2
R5. Realization from E5 to E1
R6. Assignment from E6 to E7
R7. Realization from E7 to E4
