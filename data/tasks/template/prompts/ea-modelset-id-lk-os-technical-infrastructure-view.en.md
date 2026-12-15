Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 9 relationships.
Title: Technical Infrastructure View

Elements:
E1. TechnologyService "Database Service"
E2. TechnologyService "File Service"
E3. TechnologyService "Network Service"
E4. Container "Archisurance"
E5. Device "NAS File Server" (inside E4)
E6. Node "Mainframe" (inside E4)
E7. Container "Intermediary"
E8. SystemSoftware "CICS" (inside E6)
E9. Node "Firewall" (inside E7)
E10. Device "Admin Server" (inside E7)
E11. CommunicationNetwork "LAN" (inside E7)
E12. CommunicationNetwork "BIBIT"
E13. SystemSoftware "DBMS" (inside E6)
E14. SystemSoftware "Message Queueing" (inside E6)
E15. Node "Unix Server Farm" (inside E4)
E16. Device "Unix Server" (inside E15)

Relationships:
R1. Association from E6 to E11
R2. Realization from E6 to E1
R3. Association from E15 to E11
R4. Association from E9 to E11
R5. Association from E9 to E12
R6. Realization from E9 to E3
R7. Realization from E5 to E2
R8. Association from E11 to E5
R9. Association from E11 to E10
