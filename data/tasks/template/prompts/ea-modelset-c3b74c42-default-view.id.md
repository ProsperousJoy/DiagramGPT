Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 12 hubungan.
Judul: Default View

Elemen:
E1. Device "Client Browser"
E2. TechnologyService "Web Layer"
E3. Node "Web Node" (di dalam E2)
E4. TechnologyService "API"
E5. TechnologyService "Read Service" (di dalam E4)
E6. TechnologyService "Search Service" (di dalam E4)
E7. TechnologyService "Ingest Service" (di dalam E4)
E8. Node "Read Node" (di dalam E5)
E9. Node "Search Node" (di dalam E6)
E10. Node "Ingest Node" (di dalam E7)
E11. TechnologyService "Cache"
E12. Node "Cache Node" (di dalam E11)
E13. TechnologyService "Amazon S3"
E14. TechnologyService "Database"
E15. TechnologyService "Elastic Search"
E16. Node "PostgreS Database" (di dalam E14)
E17. Node "ES Node" (di dalam E15)
E18. Artifact "Article PDF" (di dalam E13)

Hubungan:
R1. Flow dari E5 ke E13
R2. Flow dari E5 ke E11
R3. Flow dari E7 ke E15
R4. Flow dari E7 ke E11
R5. Flow dari E6 ke E15
R6. Flow dari E6 ke E11
R7. Flow dari E2 ke E4
R8. Serving dari E1 ke E2
R9. Serving dari E1 ke E2
R10. Serving dari E1 ke E2
R11. Serving dari E1 ke E2
R12. Flow dari E11 ke E14
