Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 11 hubungan.
Judul: ESDC-EA-SAS On Boarding

Elemen:
E1. Label "ESDC Enterprise Architecture Solution Architecture Services On Boarding Hierarchy Diagram"
E2. Label "All On Boarding processes for SAS Member to on board"
E3. Label "v0.1.2022-05-12"
E4. BusinessObject "ESDC Pre-Arrival Checklist"
E5. BusinessEvent "ESDC Worker Arrival (Day One)"
E6. BusinessProcess "ESDC On Boarding"
E7. BusinessObject "EA Pre-Arrival Checklist"
E8. BusinessProcess "Enterprise Architect On Boarding"
E9. BusinessObject "SAS Pre-Arrival Checklist"
E10. BusinessProcess "Solution Architecture Services On Boarding"
E11. Grouping "SAS Team On Boarding Information"
E12. Resource "New Worker Info"
E13. Resource "On-Site Work Information" (di dalam E11)
E14. Resource "Architecture Artifacts" (di dalam E11)
E15. Resource "New ESDC Worker Info" (di dalam E12)
E16. Resource "New EA Worker Info" (di dalam E15)
E17. Resource "Team Information" (di dalam E11)
E18. Resource "SAS Knowledge Base" (di dalam E11)
E19. Resource "New SAS Worker Info" (di dalam E16)
E20. Resource "SAS Services" (di dalam E11)

Hubungan:
R1. Specialization dari E6 ke E8
R2. Association dari E4 ke E5
R3. Specialization dari E8 ke E10
R4. Association dari E7 ke E5
R5. Association dari E9 ke E5
R6. Flow dari E5 ke E6
R7. Flow dari E5 ke E8
R8. Flow dari E5 ke E10
R9. Aggregation dari E12 ke E16
R10. Aggregation dari E12 ke E19
R11. Association dari E19 ke E11
