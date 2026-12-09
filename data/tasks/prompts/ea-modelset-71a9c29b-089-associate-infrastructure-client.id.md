Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 33 elemen dan 35 hubungan.
Judul: 089_Associate infrastructure->Client

Elemen:
E1. CommunicationNetwork "Associate infrastructure"
E2. Node "Client" (di dalam E1)
E3. Node "Gateway" (di dalam E1)
E4. SystemSoftware "Fluentd Client" (di dalam E2)
E5. Path "Log WebDav" (di dalam E2)
E6. SystemSoftware "WebDav" (di dalam E2)
E7. TechnologyInterface "WebDab 80/443/22" (di dalam E2)
E8. TechnologyInterface "Kafka 9092" (di dalam E3)
E9. TechnologyInterface "Elasticsearch 5601" (di dalam E3)
E10. Path "Log Kibana" (di dalam E2)
E11. SystemSoftware "Kibana" (di dalam E2)
E12. TechnologyInterface "Kibana 5601" (di dalam E2)
E13. TechnologyInterface "Quorum GW TCP/UDP 21000" (di dalam E3)
E14. Path "Log Cakeshop" (di dalam E2)
E15. SystemSoftware "Cakeshop" (di dalam E2)
E16. TechnologyInterface "Cakechop 8080" (di dalam E2)
E17. TechnologyInterface "Nginx 4444" (di dalam E3)
E18. Path "Log hydra-consent" (di dalam E2)
E19. SystemSoftware "hydra-consent" (di dalam E2)
E20. TechnologyInterface "hydra-consent ssl/tls 4445" (di dalam E2)
E21. TechnologyInterface "IPFS GW 5001" (di dalam E3)
E22. Path "Log IPFS Client" (di dalam E2)
E23. SystemSoftware "IPFS Client" (di dalam E2)
E24. TechnologyInterface "IPFS Client 5001" (di dalam E2)
E25. Path "Log contract service" (di dalam E2)
E26. SystemSoftware "Contract Service" (di dalam E2)
E27. TechnologyInterface "Contract service 8181" (di dalam E2)
E28. SystemSoftware "MongoDB" (di dalam E2)
E29. TechnologyInterface "MongoDB 27017" (di dalam E2)
E30. Path "Log mongoDB" (di dalam E2)
E31. Path "Log UPORT Service" (di dalam E2)
E32. SystemSoftware "UPORT Service" (di dalam E2)
E33. TechnologyInterface "UPORT Service 8282" (di dalam E2)

Hubungan:
R1. Flow dari E4 ke E8
R2. Triggering dari E4 ke E5
R3. Triggering dari E4 ke E10
R4. Triggering dari E4 ke E14
R5. Triggering dari E4 ke E18
R6. Triggering dari E4 ke E25
R7. Triggering dari E4 ke E30
R8. Triggering dari E4 ke E31
R9. Triggering dari E4 ke E22
R10. Flow dari E6 ke E7
R11. Triggering dari E6 ke E5
R12. Flow dari E11 ke E12
R13. Triggering dari E11 ke E10
R14. Triggering dari E11 ke E9
R15. Triggering dari E15 ke E14
R16. Flow dari E15 ke E16
R17. Triggering dari E15 ke E13
R18. Triggering dari E19 ke E18
R19. Flow dari E19 ke E20
R20. Triggering dari E19 ke E17
R21. Flow dari E26 ke E27
R22. Triggering dari E26 ke E25
R23. Triggering dari E26 ke E29
R24. Triggering dari E26 ke E13
R25. Triggering dari E32 ke E31
R26. Flow dari E32 ke E33
R27. Triggering dari E32 ke E29
R28. Triggering dari E32 ke E24
R29. Triggering dari E32 ke E13
R30. Flow dari E28 ke E29
R31. Triggering dari E28 ke E30
R32. Triggering dari E23 ke E22
R33. Flow dari E23 ke E24
R34. Flow dari E24 ke E21
R35. Flow dari E21 ke E24
