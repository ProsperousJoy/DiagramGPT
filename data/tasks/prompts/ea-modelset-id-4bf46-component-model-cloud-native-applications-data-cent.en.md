Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 45 elements and 12 relationships.
Title: Component Model: Cloud Native Applications Data Centric

Elements:
E1. Label "Cloud Native or 12/15 Factor Applications"
E2. Label "Data Driven"
E3. Label "Process Driven"
E4. Label "Server replication of key/value or objects is a standard feature in Red Hat JBoss Data Grid."
E5. Label "Red Hat JBoss Data Virtualization does not have any sync features."
E6. Container "Enterprise Information Integration"
E7. Container "Data Center A" (inside E6)
E8. Container "Data Center B" (inside E6)
E9. Container "Container" (inside E7)
E10. Container "Container" (inside E6)
E11. Label "Real time"
E12. ApplicationComponent "Application Cache" (inside E9)
E13. ApplicationComponent "Application Cache" (inside E10)
E14. Label "Queues are never synced across data centers. In Red Hat JBoss AMQ, queues have to configured to “forward” messages between servers to move the data."
E15. Container "Container" (inside E7)
E16. Container "Container"
E17. Label "This diagram was created to visually explain how data can be synced across mutiple datacenters. Imagine there is a requirement to send data from data center A to data center B and that servers in each data center are “active” and are serving applications within their datacenter. There are several different methods to perform the "sync"."
E18. ApplicationComponent "Datastore Cache" (inside E15)
E19. ApplicationComponent "Datastore Cache" (inside E16)
E20. Container "Enterprise Application Integration"
E21. Container "Data Center A" (inside E20)
E22. Container "Data Center B" (inside E20)
E23. Label "Log based messaging are never synced across data centers. If you want to store a piece of data across mutiple datacenters, the data has to be sent to each data center."
E24. Container "Container" (inside E21)
E25. Container "Container" (inside E22)
E26. ApplicationComponent "Queue Messaging" (inside E24)
E27. ApplicationComponent "Queue Messaging" (inside E25)
E28. Container "Extract Transform Load"
E29. Container "Data Center A" (inside E28)
E30. Container "Data Center B" (inside E28)
E31. Container "Container" (inside E21)
E32. Container "Container" (inside E22)
E33. Label "Would need ETL software to support server replication."
E34. Container "Container" (inside E29)
E35. Container "Container" (inside E30)
E36. ApplicationComponent "Log based Messaging" (inside E31)
E37. ApplicationComponent "Log based Messaging" (inside E32)
E38. Label "Batch"
E39. ApplicationComponent "Relational Database" (inside E34)
E40. ApplicationComponent "Relational Database" (inside E35)
E41. Container "Container" (inside E29)
E42. Container "Container" (inside E30)
E43. Label "Server replication is usually a stand feature of NoSQL database products."
E44. ApplicationComponent "NoSQL Database" (inside E41)
E45. ApplicationComponent "NoSQL Database" (inside E42)

Relationships:
R1. Line from E45 to E43
R2. Line from E44 to E43
R3. Line from E18 to E5
R4. Line from E19 to E5
R5. Line from E26 to E14
R6. Line from E36 to E23
R7. Line from E37 to E23
R8. Line from E4 to E12
R9. Line from E4 to E13
R10. Line from E33 to E39
R11. Line from E33 to E40
R12. Line from E14 to E27
