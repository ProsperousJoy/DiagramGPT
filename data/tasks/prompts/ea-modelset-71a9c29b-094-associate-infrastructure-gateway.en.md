Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 48 elements and 55 relationships.
Title: 094_Associate infrastructure->Gateway

Elements:
E1. CommunicationNetwork "Associate infrastructure"
E2. Node "Gateway" (inside E1)
E3. Node "CN1" (inside E1)
E4. SystemSoftware "Fluentd GW" (inside E2)
E5. Path "log kafka GW" (inside E2)
E6. SystemSoftware "Kafka" (inside E2)
E7. TechnologyInterface "Kafka 9092" (inside E2)
E8. TechnologyInterface "Quorum CN1 TCP/UDP 21000" (inside E3)
E9. Node "CN4"
E10. TechnologyInterface "Quorum CN4 TCP/UDP 21000" (inside E9)
E11. Path "Log logstash GW" (inside E2)
E12. SystemSoftware "Logstash" (inside E2)
E13. TechnologyInterface "Logstash 9200" (inside E2)
E14. SystemSoftware "Fluentd CN1" (inside E3)
E15. Path "Log elasticsearch GW" (inside E2)
E16. TechnologyInterface "Elasticsearch 5601" (inside E2)
E17. SystemSoftware "Elasticsearch" (inside E2)
E18. SystemSoftware "Fluentd CN4" (inside E9)
E19. Path "Log quorum GW" (inside E2)
E20. SystemSoftware "Quorum GW" (inside E2)
E21. TechnologyInterface "Quorum GW TCP/UDP 21000" (inside E2)
E22. CommunicationNetwork "Core network"
E23. Node "CN2" (inside E1)
E24. TechnologyInterface "Quorum GW 22000" (inside E2)
E25. TechnologyInterface "Quorum CN2 TCP/UDP 21000" (inside E23)
E26. TechnologyInterface "Quorum GW RAFT 41000" (inside E2)
E27. Node "CN5"
E28. TechnologyInterface "Quorum CN5 TCP/UDP 21000" (inside E27)
E29. Path "Log constellation GW" (inside E2)
E30. SystemSoftware "Constellation GW" (inside E2)
E31. TechnologyInterface "Constellation GW 9000" (inside E2)
E32. SystemSoftware "Fluentd CN2" (inside E23)
E33. Path "Log nginx" (inside E2)
E34. SystemSoftware "Nginx" (inside E2)
E35. TechnologyInterface "Nginx 4444" (inside E2)
E36. SystemSoftware "Fluentd CN5" (inside E27)
E37. Path "Log hydra" (inside E2)
E38. SystemSoftware "Hydra" (inside E2)
E39. TechnologyInterface "Hydra 4443" (inside E2)
E40. Node "CN3" (inside E1)
E41. TechnologyInterface "Quorum CN3 TCP/UDP 21000" (inside E40)
E42. Path "Log PostgreSQL" (inside E2)
E43. SystemSoftware "PostgreSQL" (inside E2)
E44. TechnologyInterface "PostgreSQL 5432" (inside E2)
E45. Path "Log IPFS GW" (inside E2)
E46. SystemSoftware "IPFS GW" (inside E2)
E47. TechnologyInterface "IPFS GW 5001" (inside E2)
E48. SystemSoftware "Fluentd CN3" (inside E40)

Relationships:
R1. Aggregation from E22 to E9
R2. Aggregation from E22 to E27
R3. Aggregation from E22 to E3
R4. Aggregation from E22 to E40
R5. Aggregation from E22 to E23
R6. Flow from E25 to E21
R7. Flow from E32 to E7
R8. Flow from E41 to E21
R9. Flow from E48 to E7
R10. Flow from E8 to E21
R11. Flow from E14 to E7
R12. Flow from E21 to E28
R13. Flow from E21 to E10
R14. Flow from E21 to E41
R15. Flow from E21 to E25
R16. Flow from E21 to E8
R17. Triggering from E4 to E42
R18. Triggering from E4 to E37
R19. Triggering from E4 to E29
R20. Triggering from E4 to E15
R21. Triggering from E4 to E11
R22. Triggering from E4 to E5
R23. Triggering from E4 to E19
R24. Flow from E4 to E7
R25. Triggering from E4 to E33
R26. Triggering from E4 to E45
R27. Triggering from E6 to E5
R28. Flow from E6 to E7
R29. Triggering from E20 to E19
R30. Flow from E20 to E21
R31. Flow from E20 to E26
R32. Flow from E20 to E24
R33. Flow from E12 to E13
R34. Triggering from E12 to E11
R35. Triggering from E12 to E7
R36. Triggering from E17 to E15
R37. Triggering from E17 to E13
R38. Flow from E17 to E16
R39. Triggering from E30 to E29
R40. Serving from E30 to E20
R41. Flow from E30 to E31
R42. Triggering from E38 to E44
R43. Triggering from E38 to E37
R44. Flow from E38 to E39
R45. Triggering from E43 to E42
R46. Flow from E43 to E44
R47. Triggering from E34 to E33
R48. Flow from E34 to E35
R49. Triggering from E34 to E39
R50. Flow from E46 to E47
R51. Triggering from E46 to E45
R52. Flow from E10 to E21
R53. Flow from E18 to E7
R54. Flow from E28 to E21
R55. Flow from E36 to E7
