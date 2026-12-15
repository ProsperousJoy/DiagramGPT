Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 19 relationships.
Title: 3.2. HeyBlue Archive - Technology

Elements:
E1. ApplicationComponent "HeyBlue Archive"
E2. SystemSoftware "Metabase"
E3. Node "Metabase SaaS"
E4. Artifact "HeyBlue Archive"
E5. Artifact "HeyBlue Athena"
E6. Node "AWS - us-east-coast-1"
E7. Grouping "Data Archiving - Aging" (inside E6)
E8. TechnologyService "AWS Glacier Deep Archive" (inside E7)
E9. Node "AWS Glacier Deep Archive" (inside E7)
E10. TechnologyService "Archive Glacier Deep Archive" (inside E7)
E11. Node "AWS Athena" (inside E6)
E12. TechnologyService "AWS Glacier" (inside E7)
E13. Node "AWS Glacier" (inside E7)
E14. TechnologyService "Archive Glacier" (inside E7)
E15. TechnologyService "AWS Athena" (inside E6)
E16. TechnologyService "AWS Glacier Instant Retrieval" (inside E7)
E17. Node "AWS Glacier Instant Retrival" (inside E7)
E18. TechnologyService "Archive Glacier Instant Retrival" (inside E7)
E19. Node "AWS Kinesis Firehose Archive" (inside E6)
E20. TechnologyService "AWS Bucket" (inside E7)
E21. Node "AWS Bucket" (inside E7)
E22. TechnologyService "Archive Bucket" (inside E7)
E23. TechnologyService "Kinesis Data Streams" (inside E6)
E24. Node "Archive Kinesis" (inside E6)
E25. TechnologyService "AWS Kinesis Firehose" (inside E6)
E26. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Relationships:
R1. Assignment from E11 to E5
R2. Flow from E11 to E7
R3. Flow from E24 to E19
R4. Serving from E23 to E24
R5. Serving from E8 to E9
R6. Assignment from E9 to E10
R7. Assignment from E13 to E14
R8. Serving from E12 to E13
R9. Serving from E16 to E17
R10. Assignment from E17 to E18
R11. Assignment from E21 to E22
R12. Serving from E20 to E21
R13. Flow from E19 to E7
R14. Serving from E25 to E19
R15. Serving from E15 to E11
R16. Assignment from E3 to E2
R17. Assignment from E3 to E4
R18. Realization from E4 to E1
R19. Realization from E5 to E1
