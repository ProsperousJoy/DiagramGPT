Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 37 elements and 27 relationships.
Title: Xero Default View

Elements:
E1. Container "Application Layer - External"
E2. ApplicationService "APNS" (inside E1)
E3. Container "Application Layer - Client"
E4. ApplicationComponent "Browser" (inside E3)
E5. ApplicationComponent "iOS" (inside E3)
E6. Container "Application Layer - Internal"
E7. ApplicationComponent "Web Framework" (inside E6)
E8. ApplicationComponent "Android" (inside E3)
E9. ApplicationComponent "MDM" (inside E6)
E10. Container "Infrastructure - Client"
E11. Device "Apple Device" (inside E10)
E12. Device "Android Device" (inside E10)
E13. Device "Phone, Tablet, Laptop" (inside E10)
E14. Container "Infrastructure - Internal"
E15. CommunicationNetwork "Pods" (inside E14)
E16. TechnologyService "Kubernetes" (inside E14)
E17. Node "commandment-db Pod" (inside E15)
E18. Node "Commandment Pod" (inside E15)
E19. Node "PHPFPM Pod" (inside E15)
E20. Node "Nginx Pod" (inside E15)
E21. Device "AWS Instance - Master" (inside E16)
E22. SystemSoftware "Laravel" (inside E19)
E23. SystemSoftware "Nginx" (inside E20)
E24. SystemSoftware "commandment" (inside E18)
E25. Device "AWS Instance - Worker 1" (inside E16)
E26. SystemSoftware "Postgres" (inside E17)
E27. SystemSoftware "commandment-api" (inside E18)
E28. Node "Redis Pod" (inside E15)
E29. Node "MariaDB Pod" (inside E15)
E30. SystemSoftware "commandment-worker" (inside E18)
E31. Device "AWS Instance - Worker 2" (inside E16)
E32. SystemSoftware "Redis" (inside E28)
E33. SystemSoftware "MariaDB" (inside E29)
E34. Node "Artisan Pod" (inside E15)
E35. SystemSoftware "Laravel event subscriber" (inside E34)
E36. SystemSoftware "Laravel worker" (inside E34)
E37. SystemSoftware "Laravel cron" (inside E34)

Relationships:
R1. Serving from E5 to E2
R2. Serving from E9 to E2
R3. Serving from E7 to E8
R4. Flow from E7 to E9
R5. Serving from E7 to E4
R6. Serving from E7 to E5
R7. Realization from E23 to E7
R8. Flow from E23 to E22
R9. Realization from E22 to E7
R10. Triggering from E22 to E27
R11. Serving from E22 to E33
R12. Realization from E24 to E9
R13. Serving from E27 to E32
R14. Serving from E30 to E28
R15. Serving from E37 to E33
R16. Serving from E35 to E33
R17. Triggering from E35 to E32
R18. Serving from E36 to E33
R19. Serving from E36 to E32
R20. Association from E16 to E15
R21. Realization from E11 to E5
R22. Serving from E11 to E24
R23. Triggering from E11 to E23
R24. Realization from E12 to E8
R25. Triggering from E12 to E23
R26. Realization from E13 to E4
R27. Triggering from E13 to E23
