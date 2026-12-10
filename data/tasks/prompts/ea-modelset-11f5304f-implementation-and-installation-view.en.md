Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Implementation and Installation View

Elements:
E1. ApplicationComponent "Financial Application"
E2. ApplicationComponent "Bank System"
E3. Node "Unix Server Farm"
E4. SystemSoftware "Financial Software" (inside E3)
E5. Device "BIBIT Server"
E6. Node "Firewall"
E7. Node "Firewall"
E8. CommunicationNetwork "LAN"
E9. CommunicationNetwork "BIBIT"
E10. CommunicationNetwork "LAN"
E11. Device "NAS File Server"

Relationships:
R1. Association from E7 to E10
R2. Association from E3 to E8
R3. Realization from E4 to E1
R4. Association from E10 to E5
R5. Realization from E5 to E2
R6. Association from E8 to E11
R7. Association from E8 to E6
R8. Association from E9 to E7
R9. Association from E6 to E9
