Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 8 hubungan.
Judul: Environments and Locations Diagram (Baseline)

Elemen:
E1. Location "Home & Away Headquarters"
E2. Grouping "Homeowner's & Travel Back Office" (di dalam E1)
E3. Grouping "Front Office" (di dalam E1)
E4. Device "FO Web Hosting Server" (di dalam E3)
E5. Device "ArchiSurance General-Purpose Server Cluster" (di dalam E2)
E6. Artifact "Web Portal Implementation" (di dalam E4)
E7. Artifact "Home & Away Financial Application implementation" (di dalam E5)
E8. CommunicationNetwork "Home & Away LAN" (di dalam E1)
E9. Device "FO General-Purpose Server" (di dalam E3)
E10. Artifact "Home & Away Policy Administration implementation" (di dalam E5)
E11. Artifact "Call Center Implementation" (di dalam E9)
E12. Artifact "CRM System Implementation" (di dalam E9)
E13. Artifact "Legal Expense CRM System" (di dalam E9)
E14. Location "LegallyYours Headquarters"
E15. Grouping "Legal Expense Back Office" (di dalam E14)
E16. Device "Legal Expense General-Purpose Server" (di dalam E15)
E17. CommunicationNetwork "ArchiSurance WAN"
E18. Artifact "Legal Expense Back Office implementation" (di dalam E16)
E19. Location "PRO-FIT Headquarters"
E20. Grouping "Shared Service Center" (di dalam E19)
E21. Grouping "Auto Back Office" (di dalam E19)
E22. Device "Auto General-Purpose Server" (di dalam E21)
E23. Device "Document Management Server" (di dalam E20)
E24. CommunicationNetwork "PRO-FIT LAN" (di dalam E19)
E25. Artifact "Auto Insurance Implementation" (di dalam E22)
E26. Artifact "DMS Implementation" (di dalam E23)

Hubungan:
R1. Association dari E17 ke E16
R2. Association dari E8 ke E5
R3. Association dari E8 ke E17
R4. Association dari E9 ke E8
R5. Association dari E4 ke E8
R6. Association dari E24 ke E23
R7. Association dari E24 ke E17
R8. Association dari E22 ke E24
