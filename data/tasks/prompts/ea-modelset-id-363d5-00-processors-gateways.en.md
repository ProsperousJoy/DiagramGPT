Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 8 relationships.
Title: 00-Processors & Gateways

Elements:
E1. Label (no label)
E2. TechnologyFunction "HTTPProcessor"
E3. TechnologyFunction "FederationGateway"
E4. TechnologyFunction "HTTPGateway"
E5. TechnologyFunction "HTTPProcessorController"
E6. Artifact "cluster"
E7. TechnologyFunction "MailerGateway"
E8. TechnologyFunction "AppPartitionsController"
E9. Label "Gateway (Шлюз): An object that encapsulates access to an external system or resource"
E10. TechnologyFunction "AppPartitions"
E11. TechnologyFunction "AppPartition"
E12. TechnologyFunction "CommandProcessor"
E13. TechnologyFunction "QueryProcessor"
E14. TechnologyFunction "Projector"

Relationships:
R1. Flow from E5 to E2
R2. Access with accessType=Read from E5 to E6
R3. Aggregation from E10 to E11 "[]"
R4. Aggregation from E11 to E12
R5. Aggregation from E11 to E13 "[]"
R6. Aggregation from E11 to E14 "[]"
R7. Flow from E8 to E10
R8. Access with accessType=Read from E8 to E6
