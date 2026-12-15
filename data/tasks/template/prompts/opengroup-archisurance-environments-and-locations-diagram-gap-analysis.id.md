Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 11 hubungan.
Judul: Environments and Locations Diagram (Gap analysis)

Elemen:
E1. Location "Home & Away Headquarters"
E2. Grouping "Front Office" (di dalam E1)
E3. Grouping "Homeowner's & Travel Back Office" (di dalam E1)
E4. Node "Data Acquisition Gateway" (di dalam E1)
E5. Device "ArchiSurance General-Purpose Server Cluster" (di dalam E3)
E6. Device "FO Web Hosting Server" (di dalam E2)
E7. Artifact "Home & Away Financial Application implementation" (di dalam E5)
E8. Artifact "Back Office Suite Implementation" (di dalam E5)
E9. Artifact "Web Portal Implementation" (di dalam E6)
E10. CommunicationNetwork "Home & Away LAN" (di dalam E1)
E11. Artifact "Home & Away Policy Administration implementation" (di dalam E5)
E12. Device "FO General-Purpose Server" (di dalam E2)
E13. Artifact "CRM System Implementation" (di dalam E12)
E14. Artifact "Legal Expense CRM System" (di dalam E12)
E15. Device "Document Management Back-Up Server" (di dalam E3)
E16. Artifact "Call Center Implementation" (di dalam E12)
E17. Artifact "DMS Implementation" (di dalam E25)
E18. CommunicationNetwork "ArchiSurance WAN"
E19. Location "LegallyYours Headquarters"
E20. Grouping "Legal Expense Back Office" (di dalam E19)
E21. Device "Legal Expense General-Purpose Server" (di dalam E20)
E22. Location "PRO-FIT Headquarters"
E23. Grouping "Shared Service Center" (di dalam E22)
E24. Artifact "Legal Expense Back Office implementation" (di dalam E21)
E25. Device "Document Management Server" (di dalam E23)
E26. Grouping "Auto Back Office" (di dalam E22)
E27. Device "Auto General-Purpose Server" (di dalam E26)
E28. CommunicationNetwork "PRO-FIT LAN" (di dalam E22)
E29. Artifact "Auto Insurance Implementation" (di dalam E27)
E30. Device "ArchiSurance Back-Up Server Cluster" (di dalam E23)

Hubungan:
R1. Association dari E18 ke E21
R2. Association dari E10 ke E5
R3. Association dari E10 ke E15
R4. Association dari E10 ke E18
R5. Association dari E4 ke E10
R6. Association dari E12 ke E10
R7. Association dari E6 ke E10
R8. Association dari E28 ke E25
R9. Association dari E28 ke E30
R10. Association dari E28 ke E18
R11. Association dari E27 ke E28
