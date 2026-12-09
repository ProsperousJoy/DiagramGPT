Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 9 relationships.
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
E9. Node "Firewall" (inside E4)
E10. Node "Firewall" (inside E7)
E11. Device "Admin Server" (inside E7)
E12. CommunicationNetwork "LAN" (inside E4)
E13. CommunicationNetwork "LAN" (inside E7)
E14. CommunicationNetwork "BIBIT"
E15. SystemSoftware "DBMS" (inside E6)
E16. SystemSoftware "Message Queing" (inside E6)
E17. Node "Unix Server Farm" (inside E4)
E18. Device "Unix Server" (inside E17)
E19. Device "Unix Server" (inside E17)

Relationships:
R1. Association from E14 to E10
R2. Association from E10 to E13
R3. Association from E13 to E11
R4. Association from E12 to E9
R5. Realization from E6 to E1
R6. Association from E6 to E12
R7. Realization from E5 to E2
R8. Realization from E9 to E3
R9. Association from E9 to E14
