Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 19 hubungan.
Judul: 3.2. HeyBlue Archive - Technology

Elemen:
E1. ApplicationComponent "HeyBlue Archive"
E2. SystemSoftware "Metabase"
E3. Node "Metabase SaaS"
E4. Artifact "HeyBlue Archive"
E5. Artifact "HeyBlue Athena"
E6. Node "AWS - us-east-coast-1"
E7. Grouping "Data Archiving - Aging" (di dalam E6)
E8. TechnologyService "AWS Glacier Deep Archive" (di dalam E7)
E9. Node "AWS Glacier Deep Archive" (di dalam E7)
E10. TechnologyService "Archive Glacier Deep Archive" (di dalam E7)
E11. Node "AWS Athena" (di dalam E6)
E12. TechnologyService "AWS Glacier" (di dalam E7)
E13. Node "AWS Glacier" (di dalam E7)
E14. TechnologyService "Archive Glacier" (di dalam E7)
E15. TechnologyService "AWS Athena" (di dalam E6)
E16. TechnologyService "AWS Glacier Instant Retrieval" (di dalam E7)
E17. Node "AWS Glacier Instant Retrival" (di dalam E7)
E18. TechnologyService "Archive Glacier Instant Retrival" (di dalam E7)
E19. Node "AWS Kinesis Firehose Archive" (di dalam E6)
E20. TechnologyService "AWS Bucket" (di dalam E7)
E21. Node "AWS Bucket" (di dalam E7)
E22. TechnologyService "Archive Bucket" (di dalam E7)
E23. TechnologyService "Kinesis Data Streams" (di dalam E6)
E24. Node "Archive Kinesis" (di dalam E6)
E25. TechnologyService "AWS Kinesis Firehose" (di dalam E6)
E26. Label "This view describes the main technology details for the referenced application, including: - Main application components - Technologies and services used for each one - Software artifacts and configurations (as assets to be governed by Hey Blue) - Runtime infraestructure (as nodes, cloud zones/regions or third party SaaS) - Main relations between the elements, identifying major data flows and dependencies as serving relations"

Hubungan:
R1. Assignment dari E11 ke E5
R2. Flow dari E11 ke E7
R3. Flow dari E24 ke E19
R4. Serving dari E23 ke E24
R5. Serving dari E8 ke E9
R6. Assignment dari E9 ke E10
R7. Assignment dari E13 ke E14
R8. Serving dari E12 ke E13
R9. Serving dari E16 ke E17
R10. Assignment dari E17 ke E18
R11. Assignment dari E21 ke E22
R12. Serving dari E20 ke E21
R13. Flow dari E19 ke E7
R14. Serving dari E25 ke E19
R15. Serving dari E15 ke E11
R16. Assignment dari E3 ke E2
R17. Assignment dari E3 ke E4
R18. Realization dari E4 ke E1
R19. Realization dari E5 ke E1
