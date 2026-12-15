Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 41 elements and 40 relationships.
Title: Hazard Monitoring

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
E25. DataObject "Record"
E26. ApplicationComponent "Hazard Monitoring System" (inside E21)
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
E39. CommunicationNetwork "LPWAN" (inside E27)
E40. Equipment "Router" (inside E30)
E41. Equipment "IOT Device" (inside E30)

Relationships:
R1. Association from E40 to E39
R2. Flow from E41 to E40
R3. Association from E37 to E34
R4. Realization from E34 to E25
R5. Flow from E35 to E36
R6. Access with accessType=Write from E32 to E34
R7. Serving from E28 to E26
R8. Association from E39 to E32
R9. Association from E31 to E39
R10. Realization from E31 to E28
R11. Association from E36 to E33
R12. Association from E36 to E38
R13. Realization from E36 to E29
R14. Flow from E36 to E35
R15. Serving from E29 to E26
R16. Realization from E26 to E19
R17. Access with accessType=Write from E26 to E25
R18. Composition from E26 to E23
R19. Composition from E26 to E24
R20. Composition from E26 to E22
R21. Realization from E23 to E16
R22. Realization from E23 to E15
R23. Realization from E22 to E20
R24. Realization from E24 to E18
R25. Realization from E24 to E17
R26. Serving from E16 to E9
R27. Serving from E20 to E12
R28. Serving from E17 to E8
R29. Serving from E18 to E6
R30. Serving from E19 to E7
R31. Serving from E15 to E10
R32. Realization from E5 to E2
R33. Triggering from E9 to E10
R34. Triggering from E10 to E8
R35. Access with accessType=Write from E7 to E4
R36. Triggering from E8 to E13
R37. Triggering from E6 to E7
R38. Triggering from E13 to E12
R39. Triggering from E13 to E6
R40. Assignment from E11 to E5
