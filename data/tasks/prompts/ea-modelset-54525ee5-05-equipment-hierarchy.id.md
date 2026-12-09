Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 10 hubungan.
Judul: 05. Equipment hierarchy

Elemen:
E1. Label "Equipment Hierarchy"
E2. Container "Typical focus of Level 4 activities"
E3. Label "Based on ISA-95 Part 1 Figure 3, Page 19, Figure 4, page 23. This view applies the ArchiMate definition of location "A location is defined as a conceptual point or extent in space." to machinery as well, since machinery occupies space. All machinery is assumed also to have a processing capacity, i.e. a node that can run control applications, including ones that are embedded."
E4. BusinessActor "Enterprise" (di dalam E2)
E5. Location "Site" (di dalam E2)
E6. Location "Area" (di dalam E2)
E7. Container "Typical focus of Level 3 activities"
E8. Location "Production unit" (di dalam E7)
E9. Location "Production line" (di dalam E7)
E10. Location "Process cell" (di dalam E7)
E11. Node "Production unit controller" (di dalam E8)
E12. Node "Production line controller" (di dalam E9)
E13. Node "Process cell controller" (di dalam E10)
E14. Location "Unit" (di dalam E7)
E15. Location "Work cell" (di dalam E7)
E16. Node "Process cell unit controller" (di dalam E14)
E17. Node "Work cell controller" (di dalam E15)
E18. Container "Actual Level 2, 1, 0 activities" (di dalam E7)
E19. BusinessFunction "Batch operations" (di dalam E18)
E20. BusinessFunction "Continuous operations" (di dalam E18)
E21. BusinessFunction "Repetitive or discrete operations" (di dalam E18)

Hubungan:
R1. Composition dari E10 ke E14
R2. Assignment dari E8 ke E20
R3. Assignment dari E14 ke E19
R4. Assignment dari E15 ke E21
R5. Composition dari E9 ke E15
R6. Composition dari E5 ke E6
R7. Serving dari E5 ke E4
R8. Composition dari E6 ke E10
R9. Composition dari E6 ke E8
R10. Composition dari E6 ke E9
