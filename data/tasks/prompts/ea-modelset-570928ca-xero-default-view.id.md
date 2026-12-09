Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 37 elemen dan 27 hubungan.
Judul: Xero Default View

Elemen:
E1. Container "Application Layer - External"
E2. ApplicationService "APNS" (di dalam E1)
E3. Container "Application Layer - Client"
E4. ApplicationComponent "Browser" (di dalam E3)
E5. ApplicationComponent "iOS" (di dalam E3)
E6. Container "Application Layer - Internal"
E7. ApplicationComponent "Web Framework" (di dalam E6)
E8. ApplicationComponent "Android" (di dalam E3)
E9. ApplicationComponent "MDM" (di dalam E6)
E10. Container "Infrastructure - Client"
E11. Device "Apple Device" (di dalam E10)
E12. Device "Android Device" (di dalam E10)
E13. Device "Phone, Tablet, Laptop" (di dalam E10)
E14. Container "Infrastructure - Internal"
E15. CommunicationNetwork "Pods" (di dalam E14)
E16. TechnologyService "Kubernetes" (di dalam E14)
E17. Node "commandment-db Pod" (di dalam E15)
E18. Node "Commandment Pod" (di dalam E15)
E19. Node "PHPFPM Pod" (di dalam E15)
E20. Node "Nginx Pod" (di dalam E15)
E21. Device "AWS Instance - Master" (di dalam E16)
E22. SystemSoftware "Laravel" (di dalam E19)
E23. SystemSoftware "Nginx" (di dalam E20)
E24. SystemSoftware "commandment" (di dalam E18)
E25. Device "AWS Instance - Worker 1" (di dalam E16)
E26. SystemSoftware "Postgres" (di dalam E17)
E27. SystemSoftware "commandment-api" (di dalam E18)
E28. Node "Redis Pod" (di dalam E15)
E29. Node "MariaDB Pod" (di dalam E15)
E30. SystemSoftware "commandment-worker" (di dalam E18)
E31. Device "AWS Instance - Worker 2" (di dalam E16)
E32. SystemSoftware "Redis" (di dalam E28)
E33. SystemSoftware "MariaDB" (di dalam E29)
E34. Node "Artisan Pod" (di dalam E15)
E35. SystemSoftware "Laravel event subscriber" (di dalam E34)
E36. SystemSoftware "Laravel worker" (di dalam E34)
E37. SystemSoftware "Laravel cron" (di dalam E34)

Hubungan:
R1. Serving dari E5 ke E2
R2. Serving dari E9 ke E2
R3. Serving dari E7 ke E8
R4. Flow dari E7 ke E9
R5. Serving dari E7 ke E4
R6. Serving dari E7 ke E5
R7. Realization dari E23 ke E7
R8. Flow dari E23 ke E22
R9. Realization dari E22 ke E7
R10. Triggering dari E22 ke E27
R11. Serving dari E22 ke E33
R12. Realization dari E24 ke E9
R13. Serving dari E27 ke E32
R14. Serving dari E30 ke E28
R15. Serving dari E37 ke E33
R16. Serving dari E35 ke E33
R17. Triggering dari E35 ke E32
R18. Serving dari E36 ke E33
R19. Serving dari E36 ke E32
R20. Association dari E16 ke E15
R21. Realization dari E11 ke E5
R22. Serving dari E11 ke E24
R23. Triggering dari E11 ke E23
R24. Realization dari E12 ke E8
R25. Triggering dari E12 ke E23
R26. Realization dari E13 ke E4
R27. Triggering dari E13 ke E23
