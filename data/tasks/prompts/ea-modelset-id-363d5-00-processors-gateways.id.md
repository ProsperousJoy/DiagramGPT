Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 8 hubungan.
Judul: 00-Processors & Gateways

Elemen:
E1. Label (tanpa label)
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

Hubungan:
R1. Flow dari E5 ke E2
R2. Access dengan accessType=Read dari E5 ke E6
R3. Aggregation dari E10 ke E11 "[]"
R4. Aggregation dari E11 ke E12
R5. Aggregation dari E11 ke E13 "[]"
R6. Aggregation dari E11 ke E14 "[]"
R7. Flow dari E8 ke E10
R8. Access dengan accessType=Read dari E8 ke E6
