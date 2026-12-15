Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 9 hubungan.
Judul: Environments and Locations Diagram (Target)

Elemen:
E1. Location "Home & Away Headquarters"
E2. Grouping "Homeowner's & Travel Back Office" (di dalam E1)
E3. Grouping "Front Office" (di dalam E1)
E4. Node "Data Acquisition Gateway" (di dalam E1)
E5. Device "ArchiSurance General-Purpose Server Cluster" (di dalam E2)
E6. Device "FO Web Hosting Server" (di dalam E3)
E7. Artifact "Back Office Suite Implementation" (di dalam E5)
E8. Artifact "Web Portal Implementation" (di dalam E6)
E9. CommunicationNetwork "Home & Away LAN" (di dalam E1)
E10. Device "Document Management Back-Up Server" (di dalam E2)
E11. Device "FO General-Purpose Server" (di dalam E3)
E12. Artifact "DMS Implementation" (di dalam E19)
E13. Artifact "Call Center Implementation" (di dalam E11)
E14. Artifact "CRM System Implementation" (di dalam E11)
E15. Location "PRO-FIT Headquarters"
E16. CommunicationNetwork "ArchiSurance WAN"
E17. CommunicationNetwork "PRO-FIT LAN" (di dalam E15)
E18. Grouping "Shared Service Center" (di dalam E15)
E19. Device "Document Management Server" (di dalam E18)
E20. Device "ArchiSurance Back-Up Server Cluster" (di dalam E18)

Hubungan:
R1. Association dari E9 ke E5
R2. Association dari E9 ke E10
R3. Association dari E9 ke E16
R4. Association dari E4 ke E9
R5. Association dari E6 ke E9
R6. Association dari E11 ke E9
R7. Association dari E17 ke E19
R8. Association dari E17 ke E20
R9. Association dari E17 ke E16
