Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 36 relationships.
Title: High Level Long Term Design

Elements:
E1. ApplicationComponent "Application"
E2. ApplicationComponent "Client Interface API"
E3. ApplicationComponent "In Process API"
E4. ApplicationComponent "Remote API"
E5. ApplicationComponent "Implementation API"
E6. ApplicationComponent "Distributed Request Evaluation" (inside E5)
E7. ApplicationComponent "Database Management" (inside E5)
E8. ApplicationComponent "Lambda Processing" (inside E5)
E9. ApplicationComponent "Indexing and Querying" (inside E5)
E10. ApplicationComponent "Wide Column Storage" (inside E5)
E11. ApplicationComponent "Structured Document Storage" (inside E5)
E12. ApplicationComponent "Binary Storage" (inside E5)
E13. ApplicationComponent "Graph & Relational Storage" (inside E5)
E14. ApplicationComponent "Key-Value Storage" (inside E5)
E15. ApplicationComponent "Data Persistence Interface" (inside E5)
E16. ApplicationComponent "Audit Logging" (inside E5)
E17. ApplicationComponent "Security Enforcement" (inside E15)
E18. ApplicationComponent "Distributed Consensus Management" (inside E5)
E19. ApplicationComponent "Replication" (inside E15)
E20. ApplicationComponent "In Memory Storage" (inside E15)
E21. ApplicationComponent "Backed Memory Storage" (inside E15)
E22. ApplicationComponent "Durable Disc Storage" (inside E15)
E23. ApplicationComponent "Disc Storage" (inside E15)

Relationships:
R1. Serving from E2 to E1
R2. Realization from E3 to E2
R3. Realization from E4 to E2
R4. Serving from E7 to E6
R5. Serving from E7 to E3
R6. Triggering from E7 to E8
R7. Flow from E7 to E16
R8. Serving from E14 to E3
R9. Serving from E14 to E6
R10. Serving from E14 to E7
R11. Serving from E14 to E8
R12. Serving from E14 to E9
R13. Serving from E14 to E10
R14. Serving from E14 to E11
R15. Serving from E14 to E12
R16. Serving from E14 to E13
R17. Serving from E14 to E16
R18. Serving from E9 to E6
R19. Serving from E9 to E3
R20. Triggering from E9 to E8
R21. Serving from E15 to E14
R22. Serving from E17 to E16
R23. Serving from E11 to E6
R24. Serving from E11 to E3
R25. Serving from E12 to E6
R26. Serving from E12 to E3
R27. Serving from E13 to E6
R28. Serving from E13 to E3
R29. Serving from E6 to E4
R30. Serving from E18 to E7
R31. Serving from E18 to E19
R32. Serving from E10 to E6
R33. Serving from E10 to E3
R34. Serving from E8 to E3
R35. Flow from E8 to E9
R36. Serving from E8 to E6
