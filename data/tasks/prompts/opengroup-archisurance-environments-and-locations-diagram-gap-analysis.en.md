Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 11 relationships.
Title: Environments and Locations Diagram (Gap analysis)

Elements:
E1. Location "Home & Away Headquarters"
E2. Grouping "Front Office" (inside E1)
E3. Grouping "Homeowner's & Travel Back Office" (inside E1)
E4. Node "Data Acquisition Gateway" (inside E1)
E5. Device "ArchiSurance General-Purpose Server Cluster" (inside E3)
E6. Device "FO Web Hosting Server" (inside E2)
E7. Artifact "Home & Away Financial Application implementation" (inside E5)
E8. Artifact "Back Office Suite Implementation" (inside E5)
E9. Artifact "Web Portal Implementation" (inside E6)
E10. CommunicationNetwork "Home & Away LAN" (inside E1)
E11. Artifact "Home & Away Policy Administration implementation" (inside E5)
E12. Device "FO General-Purpose Server" (inside E2)
E13. Artifact "CRM System Implementation" (inside E12)
E14. Artifact "Legal Expense CRM System" (inside E12)
E15. Device "Document Management Back-Up Server" (inside E3)
E16. Artifact "Call Center Implementation" (inside E12)
E17. Artifact "DMS Implementation" (inside E25)
E18. CommunicationNetwork "ArchiSurance WAN"
E19. Location "LegallyYours Headquarters"
E20. Grouping "Legal Expense Back Office" (inside E19)
E21. Device "Legal Expense General-Purpose Server" (inside E20)
E22. Location "PRO-FIT Headquarters"
E23. Grouping "Shared Service Center" (inside E22)
E24. Artifact "Legal Expense Back Office implementation" (inside E21)
E25. Device "Document Management Server" (inside E23)
E26. Grouping "Auto Back Office" (inside E22)
E27. Device "Auto General-Purpose Server" (inside E26)
E28. CommunicationNetwork "PRO-FIT LAN" (inside E22)
E29. Artifact "Auto Insurance Implementation" (inside E27)
E30. Device "ArchiSurance Back-Up Server Cluster" (inside E23)

Relationships:
R1. Association from E18 to E21
R2. Association from E10 to E5
R3. Association from E10 to E15
R4. Association from E10 to E18
R5. Association from E4 to E10
R6. Association from E12 to E10
R7. Association from E6 to E10
R8. Association from E28 to E25
R9. Association from E28 to E30
R10. Association from E28 to E18
R11. Association from E27 to E28
