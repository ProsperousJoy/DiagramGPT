Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 7 relationships.
Title: Implementation and Installation View

Elements:
E1. ApplicationComponent "Financial Application"
E2. ApplicationComponent "Bank System"
E3. Node "Unix Server Farm"
E4. SystemSoftware "Financial Software" (inside E3)
E5. Device "BIBIT Server"
E6. Node "Firewall"
E7. CommunicationNetwork "LAN"
E8. CommunicationNetwork "BIBIT"
E9. Device "NAS File Server"

Relationships:
R1. Association from E3 to E7
R2. Realization from E4 to E1
R3. Realization from E5 to E2
R4. Association from E6 to E8
R5. Association from E6 to E7
R6. Association from E7 to E9
R7. Association from E7 to E5
