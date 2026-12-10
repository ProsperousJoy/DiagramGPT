Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 41 elemen dan 40 hubungan.
Judul: Hazard Monitoring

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
E25. DataObject "Record"
E26. ApplicationComponent "Hazard Monitoring System" (di dalam E21)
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
E39. CommunicationNetwork "LPWAN" (di dalam E27)
E40. Equipment "Router" (di dalam E30)
E41. Equipment "IOT Device" (di dalam E30)

Hubungan:
R1. Association dari E40 ke E39
R2. Flow dari E41 ke E40
R3. Association dari E37 ke E34
R4. Realization dari E34 ke E25
R5. Flow dari E35 ke E36
R6. Access dengan accessType=Write dari E32 ke E34
R7. Serving dari E28 ke E26
R8. Association dari E39 ke E32
R9. Association dari E31 ke E39
R10. Realization dari E31 ke E28
R11. Association dari E36 ke E33
R12. Association dari E36 ke E38
R13. Realization dari E36 ke E29
R14. Flow dari E36 ke E35
R15. Serving dari E29 ke E26
R16. Realization dari E26 ke E19
R17. Access dengan accessType=Write dari E26 ke E25
R18. Composition dari E26 ke E23
R19. Composition dari E26 ke E24
R20. Composition dari E26 ke E22
R21. Realization dari E23 ke E16
R22. Realization dari E23 ke E15
R23. Realization dari E22 ke E20
R24. Realization dari E24 ke E18
R25. Realization dari E24 ke E17
R26. Serving dari E16 ke E9
R27. Serving dari E20 ke E12
R28. Serving dari E17 ke E8
R29. Serving dari E18 ke E6
R30. Serving dari E19 ke E7
R31. Serving dari E15 ke E10
R32. Realization dari E5 ke E2
R33. Triggering dari E9 ke E10
R34. Triggering dari E10 ke E8
R35. Access dengan accessType=Write dari E7 ke E4
R36. Triggering dari E8 ke E13
R37. Triggering dari E6 ke E7
R38. Triggering dari E13 ke E12
R39. Triggering dari E13 ke E6
R40. Assignment dari E11 ke E5
