Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 50 elements and 50 relationships.
Title: Harzard Monitoring Process

Elements:
E1. Grouping "External Business Service"
E2. BusinessService "Hazard Monitoring Service" (inside E1)
E3. Grouping "Hazard Monitoring Process"
E4. BusinessObject "Recorded Event" (inside E3)
E5. BusinessProcess "Monitoring System Managment Process" (inside E3)
E6. BusinessProcess "Validate Recording" (inside E5)
E7. BusinessProcess "Store recordings" (inside E5)
E8. BusinessProcess "Capture Real Time Recording" (inside E5)
E9. BusinessProcess "Setup and configuration" (inside E5)
E10. BusinessProcess "Start recording" (inside E5)
E11. BusinessActor "Technician" (inside E3)
E12. BusinessProcess "Notifications and Updates" (inside E5)
E13. AndJunction "Junction" (inside E5)
E14. Grouping "External Application Services"
E15. ApplicationService "Recording" (inside E14)
E16. ApplicationService "Configuration & Identification" (inside E14)
E17. ApplicationService "Real Time Processing" (inside E14)
E18. ApplicationService "Parsing and Validation" (inside E14)
E19. ApplicationService "Storage Service" (inside E14)
E20. ApplicationService "Notification" (inside E14)
E21. Grouping "Apllication Components and Services"
E22. ApplicationComponent "Notification App" (inside E21)
E23. ApplicationComponent "Web Console" (inside E21)
E24. ApplicationComponent "Video and Image Processing App" (inside E21)
E25. ApplicationComponent "Hazard Monitoring System" (inside E21)
E26. DataObject "Record"
E27. Grouping "Tecnology Layer"
E28. TechnologyService "Database Service" (inside E27)
E29. TechnologyService "File Access" (inside E27)
E30. Location "Bolzano" (inside E27)
E31. Node "Mainframe" (inside E27)
E32. Device "PC Viewing Station" (inside E27)
E33. SystemSoftware "Application Server" (inside E31)
E34. Artifact "Data File" (inside E30)
E35. Device "Local FIle Storage System" (inside E30)
E36. SystemSoftware "File Server" (inside E31)
E37. Artifact "Database Record" (inside E30)
E38. SystemSoftware "DBMS" (inside E31)
E39. Equipment "Router" (inside E30)
E40. Equipment "IOT Device" (inside E30)
E41. CommunicationNetwork "LPWAN" (inside E27)
E42. Device "Commvault Backup" (inside E27)
E43. CommunicationNetwork "LAN" (inside E27)
E44. Device "Cisco Identity Service Engine" (inside E27)
E45. Node "Cloud" (inside E27)
E46. Node "DBMS VM" (inside E45)
E47. Node "Application Server VM" (inside E45)
E48. Node "Storage" (inside E45)
E49. Node "File Server VM" (inside E45)
E50. Node "DMS VM" (inside E45)

Relationships:
R1. Association from E39 to E41
R2. Association from E37 to E34
R3. Realization from E34 to E26
R4. Flow from E35 to E36
R5. Flow from E40 to E39
R6. Access with accessType=Write from E32 to E34
R7. Serving from E28 to E25
R8. Association from E41 to E32
R9. Aggregation from E41 to E31
R10. Composition from E41 to E43
R11. Realization from E31 to E28
R12. Association from E36 to E33
R13. Flow from E36 to E35
R14. Association from E36 to E38
R15. Realization from E36 to E29
R16. Serving from E29 to E25
R17. Realization from E45 to E28
R18. Realization from E45 to E29
R19. Association from E42 to E43
R20. Association from E42 to E45
R21. Association from E44 to E45
R22. Association from E43 to E44
R23. Access with accessType=Write from E25 to E26
R24. Flow from E25 to E23
R25. Flow from E25 to E22
R26. Flow from E25 to E24
R27. Realization from E23 to E16
R28. Realization from E23 to E15
R29. Flow from E23 to E25
R30. Realization from E22 to E20
R31. Flow from E22 to E25
R32. Realization from E24 to E17
R33. Realization from E24 to E18
R34. Flow from E24 to E25
R35. Serving from E16 to E9
R36. Serving from E20 to E12
R37. Serving from E17 to E8
R38. Serving from E18 to E6
R39. Serving from E19 to E7
R40. Serving from E19 to E25
R41. Serving from E15 to E10
R42. Realization from E5 to E2
R43. Triggering from E9 to E10
R44. Triggering from E10 to E8
R45. Access with accessType=Write from E7 to E4
R46. Triggering from E8 to E13
R47. Triggering from E6 to E7
R48. Triggering from E13 to E12
R49. Triggering from E13 to E6
R50. Assignment from E11 to E5
