Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 35 relationships.
Title: 089_Associate infrastructure->Client

Elements:
E1. CommunicationNetwork "Associate infrastructure"
E2. Node "Client" (inside E1)
E3. Node "Gateway" (inside E1)
E4. SystemSoftware "Fluentd Client" (inside E2)
E5. Path "Log WebDav" (inside E2)
E6. SystemSoftware "WebDav" (inside E2)
E7. TechnologyInterface "WebDab 80/443/22" (inside E2)
E8. TechnologyInterface "Kafka 9092" (inside E3)
E9. TechnologyInterface "Elasticsearch 5601" (inside E3)
E10. Path "Log Kibana" (inside E2)
E11. SystemSoftware "Kibana" (inside E2)
E12. TechnologyInterface "Kibana 5601" (inside E2)
E13. TechnologyInterface "Quorum GW TCP/UDP 21000" (inside E3)
E14. Path "Log Cakeshop" (inside E2)
E15. SystemSoftware "Cakeshop" (inside E2)
E16. TechnologyInterface "Cakechop 8080" (inside E2)
E17. TechnologyInterface "Nginx 4444" (inside E3)
E18. Path "Log hydra-consent" (inside E2)
E19. SystemSoftware "hydra-consent" (inside E2)
E20. TechnologyInterface "hydra-consent ssl/tls 4445" (inside E2)
E21. TechnologyInterface "IPFS GW 5001" (inside E3)
E22. Path "Log IPFS Client" (inside E2)
E23. SystemSoftware "IPFS Client" (inside E2)
E24. TechnologyInterface "IPFS Client 5001" (inside E2)
E25. Path "Log contract service" (inside E2)
E26. SystemSoftware "Contract Service" (inside E2)
E27. TechnologyInterface "Contract service 8181" (inside E2)
E28. SystemSoftware "MongoDB" (inside E2)
E29. TechnologyInterface "MongoDB 27017" (inside E2)
E30. Path "Log mongoDB" (inside E2)
E31. Path "Log UPORT Service" (inside E2)
E32. SystemSoftware "UPORT Service" (inside E2)
E33. TechnologyInterface "UPORT Service 8282" (inside E2)

Relationships:
R1. Flow from E4 to E8
R2. Triggering from E4 to E5
R3. Triggering from E4 to E10
R4. Triggering from E4 to E14
R5. Triggering from E4 to E18
R6. Triggering from E4 to E25
R7. Triggering from E4 to E30
R8. Triggering from E4 to E31
R9. Triggering from E4 to E22
R10. Flow from E6 to E7
R11. Triggering from E6 to E5
R12. Flow from E11 to E12
R13. Triggering from E11 to E10
R14. Triggering from E11 to E9
R15. Triggering from E15 to E14
R16. Flow from E15 to E16
R17. Triggering from E15 to E13
R18. Triggering from E19 to E18
R19. Flow from E19 to E20
R20. Triggering from E19 to E17
R21. Flow from E26 to E27
R22. Triggering from E26 to E25
R23. Triggering from E26 to E29
R24. Triggering from E26 to E13
R25. Triggering from E32 to E31
R26. Flow from E32 to E33
R27. Triggering from E32 to E29
R28. Triggering from E32 to E24
R29. Triggering from E32 to E13
R30. Flow from E28 to E29
R31. Triggering from E28 to E30
R32. Triggering from E23 to E22
R33. Flow from E23 to E24
R34. Flow from E24 to E21
R35. Flow from E21 to E24
