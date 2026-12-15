Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 10 relationships.
Title: 05. Equipment hierarchy

Elements:
E1. Label "Equipment Hierarchy"
E2. Container "Typical focus of Level 4 activities"
E3. Label "Based on ISA-95 Part 1 Figure 3, Page 19, Figure 4, page 23. This view applies the ArchiMate definition of location "A location is defined as a conceptual point or extent in space." to machinery as well, since machinery occupies space. All machinery is assumed also to have a processing capacity, i.e. a node that can run control applications, including ones that are embedded."
E4. BusinessActor "Enterprise" (inside E2)
E5. Location "Site" (inside E2)
E6. Location "Area" (inside E2)
E7. Container "Typical focus of Level 3 activities"
E8. Location "Production unit" (inside E7)
E9. Location "Production line" (inside E7)
E10. Location "Process cell" (inside E7)
E11. Node "Production unit controller" (inside E8)
E12. Node "Production line controller" (inside E9)
E13. Node "Process cell controller" (inside E10)
E14. Location "Unit" (inside E7)
E15. Location "Work cell" (inside E7)
E16. Node "Process cell unit controller" (inside E14)
E17. Node "Work cell controller" (inside E15)
E18. Container "Actual Level 2, 1, 0 activities" (inside E7)
E19. BusinessFunction "Batch operations" (inside E18)
E20. BusinessFunction "Continuous operations" (inside E18)
E21. BusinessFunction "Repetitive or discrete operations" (inside E18)

Relationships:
R1. Composition from E10 to E14
R2. Assignment from E8 to E20
R3. Assignment from E14 to E19
R4. Assignment from E15 to E21
R5. Composition from E9 to E15
R6. Composition from E5 to E6
R7. Serving from E5 to E4
R8. Composition from E6 to E10
R9. Composition from E6 to E8
R10. Composition from E6 to E9
