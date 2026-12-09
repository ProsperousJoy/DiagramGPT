Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 50 elemen dan 50 hubungan.
Judul: Harzard Monitoring Process

Elemen:
E1. Grouping "External Business Service"
E2. BusinessService "Hazard Monitoring Service" (di dalam E1)
E3. Grouping "Hazard Monitoring Process"
E4. BusinessObject "Recorded Event" (di dalam E3)
E5. BusinessProcess "Monitoring System Managment Process" (di dalam E3)
E6. BusinessProcess "Validate Recording" (di dalam E5)
E7. BusinessProcess "Store recordings" (di dalam E5)
E8. BusinessProcess "Capture Real Time Recording" (di dalam E5)
E9. BusinessProcess "Setup and configuration" (di dalam E5)
E10. BusinessProcess "Start recording" (di dalam E5)
E11. BusinessActor "Technician" (di dalam E3)
E12. BusinessProcess "Notifications and Updates" (di dalam E5)
E13. AndJunction "Junction" (di dalam E5)
E14. Grouping "External Application Services"
E15. ApplicationService "Recording" (di dalam E14)
E16. ApplicationService "Configuration & Identification" (di dalam E14)
E17. ApplicationService "Real Time Processing" (di dalam E14)
E18. ApplicationService "Parsing and Validation" (di dalam E14)
E19. ApplicationService "Storage Service" (di dalam E14)
E20. ApplicationService "Notification" (di dalam E14)
E21. Grouping "Apllication Components and Services"
E22. ApplicationComponent "Notification App" (di dalam E21)
E23. ApplicationComponent "Web Console" (di dalam E21)
E24. ApplicationComponent "Video and Image Processing App" (di dalam E21)
E25. ApplicationComponent "Hazard Monitoring System" (di dalam E21)
E26. DataObject "Record"
E27. Grouping "Tecnology Layer"
E28. TechnologyService "Database Service" (di dalam E27)
E29. TechnologyService "File Access" (di dalam E27)
E30. Location "Bolzano" (di dalam E27)
E31. Node "Mainframe" (di dalam E27)
E32. Device "PC Viewing Station" (di dalam E27)
E33. SystemSoftware "Application Server" (di dalam E31)
E34. Artifact "Data File" (di dalam E30)
E35. Device "Local FIle Storage System" (di dalam E30)
E36. SystemSoftware "File Server" (di dalam E31)
E37. Artifact "Database Record" (di dalam E30)
E38. SystemSoftware "DBMS" (di dalam E31)
E39. Equipment "Router" (di dalam E30)
E40. Equipment "IOT Device" (di dalam E30)
E41. CommunicationNetwork "LPWAN" (di dalam E27)
E42. Device "Commvault Backup" (di dalam E27)
E43. CommunicationNetwork "LAN" (di dalam E27)
E44. Device "Cisco Identity Service Engine" (di dalam E27)
E45. Node "Cloud" (di dalam E27)
E46. Node "DBMS VM" (di dalam E45)
E47. Node "Application Server VM" (di dalam E45)
E48. Node "Storage" (di dalam E45)
E49. Node "File Server VM" (di dalam E45)
E50. Node "DMS VM" (di dalam E45)

Hubungan:
R1. Association dari E39 ke E41
R2. Association dari E37 ke E34
R3. Realization dari E34 ke E26
R4. Flow dari E35 ke E36
R5. Flow dari E40 ke E39
R6. Access dengan accessType=Write dari E32 ke E34
R7. Serving dari E28 ke E25
R8. Association dari E41 ke E32
R9. Aggregation dari E41 ke E31
R10. Composition dari E41 ke E43
R11. Realization dari E31 ke E28
R12. Association dari E36 ke E33
R13. Flow dari E36 ke E35
R14. Association dari E36 ke E38
R15. Realization dari E36 ke E29
R16. Serving dari E29 ke E25
R17. Realization dari E45 ke E28
R18. Realization dari E45 ke E29
R19. Association dari E42 ke E43
R20. Association dari E42 ke E45
R21. Association dari E44 ke E45
R22. Association dari E43 ke E44
R23. Access dengan accessType=Write dari E25 ke E26
R24. Flow dari E25 ke E23
R25. Flow dari E25 ke E22
R26. Flow dari E25 ke E24
R27. Realization dari E23 ke E16
R28. Realization dari E23 ke E15
R29. Flow dari E23 ke E25
R30. Realization dari E22 ke E20
R31. Flow dari E22 ke E25
R32. Realization dari E24 ke E17
R33. Realization dari E24 ke E18
R34. Flow dari E24 ke E25
R35. Serving dari E16 ke E9
R36. Serving dari E20 ke E12
R37. Serving dari E17 ke E8
R38. Serving dari E18 ke E6
R39. Serving dari E19 ke E7
R40. Serving dari E19 ke E25
R41. Serving dari E15 ke E10
R42. Realization dari E5 ke E2
R43. Triggering dari E9 ke E10
R44. Triggering dari E10 ke E8
R45. Access dengan accessType=Write dari E7 ke E4
R46. Triggering dari E8 ke E13
R47. Triggering dari E6 ke E7
R48. Triggering dari E13 ke E12
R49. Triggering dari E13 ke E6
R50. Assignment dari E11 ke E5
