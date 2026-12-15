Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 7 relationships.
Title: Infrastructure view

Elements:
E1. TechnologyService "Database service"
E2. TechnologyService "Language service"
E3. TechnologyService "Messaging service"
E4. TechnologyService "Network service"
E5. Node "Mainframe"
E6. TechnologyFunction "Authentication & Authorization"
E7. Node "Distributed Servers"
E8. Node "Partition 1" (inside E5)
E9. Node "Partition 2" (inside E5)
E10. SystemSoftware "DBMS" (inside E9)
E11. CommunicationNetwork "LAN"
E12. SystemSoftware "Message Queuing" (inside E9)
E13. SystemSoftware "Operating system" (inside E7)
E14. Device "Hardware device" (inside E9)

Relationships:
R1. Realization from E5 to E1
R2. Realization from E5 to E2
R3. Realization from E5 to E3
R4. Association from E5 to E11
R5. Association from E7 to E11
R6. Assignment from E7 to E6
R7. Realization from E6 to E4
