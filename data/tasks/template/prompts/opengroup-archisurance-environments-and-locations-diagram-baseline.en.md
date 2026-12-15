Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 8 relationships.
Title: Environments and Locations Diagram (Baseline)

Elements:
E1. Location "Home & Away Headquarters"
E2. Grouping "Homeowner's & Travel Back Office" (inside E1)
E3. Grouping "Front Office" (inside E1)
E4. Device "FO Web Hosting Server" (inside E3)
E5. Device "ArchiSurance General-Purpose Server Cluster" (inside E2)
E6. Artifact "Web Portal Implementation" (inside E4)
E7. Artifact "Home & Away Financial Application implementation" (inside E5)
E8. CommunicationNetwork "Home & Away LAN" (inside E1)
E9. Device "FO General-Purpose Server" (inside E3)
E10. Artifact "Home & Away Policy Administration implementation" (inside E5)
E11. Artifact "Call Center Implementation" (inside E9)
E12. Artifact "CRM System Implementation" (inside E9)
E13. Artifact "Legal Expense CRM System" (inside E9)
E14. Location "LegallyYours Headquarters"
E15. Grouping "Legal Expense Back Office" (inside E14)
E16. Device "Legal Expense General-Purpose Server" (inside E15)
E17. CommunicationNetwork "ArchiSurance WAN"
E18. Artifact "Legal Expense Back Office implementation" (inside E16)
E19. Location "PRO-FIT Headquarters"
E20. Grouping "Shared Service Center" (inside E19)
E21. Grouping "Auto Back Office" (inside E19)
E22. Device "Auto General-Purpose Server" (inside E21)
E23. Device "Document Management Server" (inside E20)
E24. CommunicationNetwork "PRO-FIT LAN" (inside E19)
E25. Artifact "Auto Insurance Implementation" (inside E22)
E26. Artifact "DMS Implementation" (inside E23)

Relationships:
R1. Association from E17 to E16
R2. Association from E8 to E5
R3. Association from E8 to E17
R4. Association from E9 to E8
R5. Association from E4 to E8
R6. Association from E24 to E23
R7. Association from E24 to E17
R8. Association from E22 to E24
