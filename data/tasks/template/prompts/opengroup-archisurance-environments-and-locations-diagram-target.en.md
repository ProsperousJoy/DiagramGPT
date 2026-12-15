Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 9 relationships.
Title: Environments and Locations Diagram (Target)

Elements:
E1. Location "Home & Away Headquarters"
E2. Grouping "Homeowner's & Travel Back Office" (inside E1)
E3. Grouping "Front Office" (inside E1)
E4. Node "Data Acquisition Gateway" (inside E1)
E5. Device "ArchiSurance General-Purpose Server Cluster" (inside E2)
E6. Device "FO Web Hosting Server" (inside E3)
E7. Artifact "Back Office Suite Implementation" (inside E5)
E8. Artifact "Web Portal Implementation" (inside E6)
E9. CommunicationNetwork "Home & Away LAN" (inside E1)
E10. Device "Document Management Back-Up Server" (inside E2)
E11. Device "FO General-Purpose Server" (inside E3)
E12. Artifact "DMS Implementation" (inside E19)
E13. Artifact "Call Center Implementation" (inside E11)
E14. Artifact "CRM System Implementation" (inside E11)
E15. Location "PRO-FIT Headquarters"
E16. CommunicationNetwork "ArchiSurance WAN"
E17. CommunicationNetwork "PRO-FIT LAN" (inside E15)
E18. Grouping "Shared Service Center" (inside E15)
E19. Device "Document Management Server" (inside E18)
E20. Device "ArchiSurance Back-Up Server Cluster" (inside E18)

Relationships:
R1. Association from E9 to E5
R2. Association from E9 to E10
R3. Association from E9 to E16
R4. Association from E4 to E9
R5. Association from E6 to E9
R6. Association from E11 to E9
R7. Association from E17 to E19
R8. Association from E17 to E20
R9. Association from E17 to E16
