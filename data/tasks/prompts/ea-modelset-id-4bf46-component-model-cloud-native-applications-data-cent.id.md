Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 45 elemen dan 12 hubungan.
Judul: Component Model: Cloud Native Applications Data Centric

Elemen:
E1. Label "Cloud Native or 12/15 Factor Applications"
E2. Label "Data Driven"
E3. Label "Process Driven"
E4. Label "Server replication of key/value or objects is a standard feature in Red Hat JBoss Data Grid."
E5. Label "Red Hat JBoss Data Virtualization does not have any sync features."
E6. Container "Enterprise Information Integration"
E7. Container "Data Center A" (di dalam E6)
E8. Container "Data Center B" (di dalam E6)
E9. Container "Container" (di dalam E7)
E10. Container "Container" (di dalam E6)
E11. Label "Real time"
E12. ApplicationComponent "Application Cache" (di dalam E9)
E13. ApplicationComponent "Application Cache" (di dalam E10)
E14. Label "Queues are never synced across data centers. In Red Hat JBoss AMQ, queues have to configured to “forward” messages between servers to move the data."
E15. Container "Container" (di dalam E7)
E16. Container "Container"
E17. Label "This diagram was created to visually explain how data can be synced across mutiple datacenters. Imagine there is a requirement to send data from data center A to data center B and that servers in each data center are “active” and are serving applications within their datacenter. There are several different methods to perform the "sync"."
E18. ApplicationComponent "Datastore Cache" (di dalam E15)
E19. ApplicationComponent "Datastore Cache" (di dalam E16)
E20. Container "Enterprise Application Integration"
E21. Container "Data Center A" (di dalam E20)
E22. Container "Data Center B" (di dalam E20)
E23. Label "Log based messaging are never synced across data centers. If you want to store a piece of data across mutiple datacenters, the data has to be sent to each data center."
E24. Container "Container" (di dalam E21)
E25. Container "Container" (di dalam E22)
E26. ApplicationComponent "Queue Messaging" (di dalam E24)
E27. ApplicationComponent "Queue Messaging" (di dalam E25)
E28. Container "Extract Transform Load"
E29. Container "Data Center A" (di dalam E28)
E30. Container "Data Center B" (di dalam E28)
E31. Container "Container" (di dalam E21)
E32. Container "Container" (di dalam E22)
E33. Label "Would need ETL software to support server replication."
E34. Container "Container" (di dalam E29)
E35. Container "Container" (di dalam E30)
E36. ApplicationComponent "Log based Messaging" (di dalam E31)
E37. ApplicationComponent "Log based Messaging" (di dalam E32)
E38. Label "Batch"
E39. ApplicationComponent "Relational Database" (di dalam E34)
E40. ApplicationComponent "Relational Database" (di dalam E35)
E41. Container "Container" (di dalam E29)
E42. Container "Container" (di dalam E30)
E43. Label "Server replication is usually a stand feature of NoSQL database products."
E44. ApplicationComponent "NoSQL Database" (di dalam E41)
E45. ApplicationComponent "NoSQL Database" (di dalam E42)

Hubungan:
R1. Line dari E45 ke E43
R2. Line dari E44 ke E43
R3. Line dari E18 ke E5
R4. Line dari E19 ke E5
R5. Line dari E26 ke E14
R6. Line dari E36 ke E23
R7. Line dari E37 ke E23
R8. Line dari E4 ke E12
R9. Line dari E4 ke E13
R10. Line dari E33 ke E39
R11. Line dari E33 ke E40
R12. Line dari E14 ke E27
