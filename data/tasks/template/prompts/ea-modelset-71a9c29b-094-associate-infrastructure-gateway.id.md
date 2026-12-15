Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 48 elemen dan 55 hubungan.
Judul: 094_Associate infrastructure->Gateway

Elemen:
E1. CommunicationNetwork "Associate infrastructure"
E2. Node "Gateway" (di dalam E1)
E3. Node "CN1" (di dalam E1)
E4. SystemSoftware "Fluentd GW" (di dalam E2)
E5. Path "log kafka GW" (di dalam E2)
E6. SystemSoftware "Kafka" (di dalam E2)
E7. TechnologyInterface "Kafka 9092" (di dalam E2)
E8. TechnologyInterface "Quorum CN1 TCP/UDP 21000" (di dalam E3)
E9. Node "CN4"
E10. TechnologyInterface "Quorum CN4 TCP/UDP 21000" (di dalam E9)
E11. Path "Log logstash GW" (di dalam E2)
E12. SystemSoftware "Logstash" (di dalam E2)
E13. TechnologyInterface "Logstash 9200" (di dalam E2)
E14. SystemSoftware "Fluentd CN1" (di dalam E3)
E15. Path "Log elasticsearch GW" (di dalam E2)
E16. TechnologyInterface "Elasticsearch 5601" (di dalam E2)
E17. SystemSoftware "Elasticsearch" (di dalam E2)
E18. SystemSoftware "Fluentd CN4" (di dalam E9)
E19. Path "Log quorum GW" (di dalam E2)
E20. SystemSoftware "Quorum GW" (di dalam E2)
E21. TechnologyInterface "Quorum GW TCP/UDP 21000" (di dalam E2)
E22. CommunicationNetwork "Core network"
E23. Node "CN2" (di dalam E1)
E24. TechnologyInterface "Quorum GW 22000" (di dalam E2)
E25. TechnologyInterface "Quorum CN2 TCP/UDP 21000" (di dalam E23)
E26. TechnologyInterface "Quorum GW RAFT 41000" (di dalam E2)
E27. Node "CN5"
E28. TechnologyInterface "Quorum CN5 TCP/UDP 21000" (di dalam E27)
E29. Path "Log constellation GW" (di dalam E2)
E30. SystemSoftware "Constellation GW" (di dalam E2)
E31. TechnologyInterface "Constellation GW 9000" (di dalam E2)
E32. SystemSoftware "Fluentd CN2" (di dalam E23)
E33. Path "Log nginx" (di dalam E2)
E34. SystemSoftware "Nginx" (di dalam E2)
E35. TechnologyInterface "Nginx 4444" (di dalam E2)
E36. SystemSoftware "Fluentd CN5" (di dalam E27)
E37. Path "Log hydra" (di dalam E2)
E38. SystemSoftware "Hydra" (di dalam E2)
E39. TechnologyInterface "Hydra 4443" (di dalam E2)
E40. Node "CN3" (di dalam E1)
E41. TechnologyInterface "Quorum CN3 TCP/UDP 21000" (di dalam E40)
E42. Path "Log PostgreSQL" (di dalam E2)
E43. SystemSoftware "PostgreSQL" (di dalam E2)
E44. TechnologyInterface "PostgreSQL 5432" (di dalam E2)
E45. Path "Log IPFS GW" (di dalam E2)
E46. SystemSoftware "IPFS GW" (di dalam E2)
E47. TechnologyInterface "IPFS GW 5001" (di dalam E2)
E48. SystemSoftware "Fluentd CN3" (di dalam E40)

Hubungan:
R1. Aggregation dari E22 ke E9
R2. Aggregation dari E22 ke E27
R3. Aggregation dari E22 ke E3
R4. Aggregation dari E22 ke E40
R5. Aggregation dari E22 ke E23
R6. Flow dari E25 ke E21
R7. Flow dari E32 ke E7
R8. Flow dari E41 ke E21
R9. Flow dari E48 ke E7
R10. Flow dari E8 ke E21
R11. Flow dari E14 ke E7
R12. Flow dari E21 ke E28
R13. Flow dari E21 ke E10
R14. Flow dari E21 ke E41
R15. Flow dari E21 ke E25
R16. Flow dari E21 ke E8
R17. Triggering dari E4 ke E42
R18. Triggering dari E4 ke E37
R19. Triggering dari E4 ke E29
R20. Triggering dari E4 ke E15
R21. Triggering dari E4 ke E11
R22. Triggering dari E4 ke E5
R23. Triggering dari E4 ke E19
R24. Flow dari E4 ke E7
R25. Triggering dari E4 ke E33
R26. Triggering dari E4 ke E45
R27. Triggering dari E6 ke E5
R28. Flow dari E6 ke E7
R29. Triggering dari E20 ke E19
R30. Flow dari E20 ke E21
R31. Flow dari E20 ke E26
R32. Flow dari E20 ke E24
R33. Flow dari E12 ke E13
R34. Triggering dari E12 ke E11
R35. Triggering dari E12 ke E7
R36. Triggering dari E17 ke E15
R37. Triggering dari E17 ke E13
R38. Flow dari E17 ke E16
R39. Triggering dari E30 ke E29
R40. Serving dari E30 ke E20
R41. Flow dari E30 ke E31
R42. Triggering dari E38 ke E44
R43. Triggering dari E38 ke E37
R44. Flow dari E38 ke E39
R45. Triggering dari E43 ke E42
R46. Flow dari E43 ke E44
R47. Triggering dari E34 ke E33
R48. Flow dari E34 ke E35
R49. Triggering dari E34 ke E39
R50. Flow dari E46 ke E47
R51. Triggering dari E46 ke E45
R52. Flow dari E10 ke E21
R53. Flow dari E18 ke E7
R54. Flow dari E28 ke E21
R55. Flow dari E36 ke E7
