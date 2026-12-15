Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 12 relationships.
Title: Default View

Elements:
E1. Device "Client Browser"
E2. TechnologyService "Web Layer"
E3. Node "Web Node" (inside E2)
E4. TechnologyService "API"
E5. TechnologyService "Read Service" (inside E4)
E6. TechnologyService "Search Service" (inside E4)
E7. TechnologyService "Ingest Service" (inside E4)
E8. Node "Read Node" (inside E5)
E9. Node "Search Node" (inside E6)
E10. Node "Ingest Node" (inside E7)
E11. TechnologyService "Cache"
E12. Node "Cache Node" (inside E11)
E13. TechnologyService "Amazon S3"
E14. TechnologyService "Database"
E15. TechnologyService "Elastic Search"
E16. Node "PostgreS Database" (inside E14)
E17. Node "ES Node" (inside E15)
E18. Artifact "Article PDF" (inside E13)

Relationships:
R1. Flow from E5 to E13
R2. Flow from E5 to E11
R3. Flow from E7 to E15
R4. Flow from E7 to E11
R5. Flow from E6 to E15
R6. Flow from E6 to E11
R7. Flow from E2 to E4
R8. Serving from E1 to E2
R9. Serving from E1 to E2
R10. Serving from E1 to E2
R11. Serving from E1 to E2
R12. Flow from E11 to E14
