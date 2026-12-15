Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 5 relationships.
Title: Default View

Elements:
E1. Grouping "Package"
E2. Grouping "OS"
E3. Grouping "Controller" (inside E1)
E4. Grouping "Model" (inside E3)
E5. ApplicationComponent "Linux Kernel" (inside E2)
E6. DataObject "Main" (inside E3)
E7. DataObject "GI" (inside E4)
E8. DataObject "Helpers" (inside E4)
E9. ApplicationComponent "Python" (inside E2)
E10. DataObject "SAT" (inside E4)
E11. ApplicationComponent "Traces" (inside E2)
E12. Grouping "Assets (Storage)" (inside E3)
E13. ApplicationService "Graphs" (inside E12)
E14. ApplicationService "Systems" (inside E12)
E15. ApplicationService "Cryptominisat" (inside E12)
E16. ApplicationService "Results" (inside E12)

Relationships:
R1. Triggering from E2 to E12
R2. Triggering from E4 to E2
R3. Association from E7 to E10
R4. Association from E7 to E8
R5. Association from E10 to E8
