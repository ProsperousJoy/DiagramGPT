Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 19 hubungan.
Judul: Archi Collaboration (GIT flow)

Elemen:
E1. BusinessActor "User"
E2. SystemSoftware "Java"
E3. Device "Laptop"
E4. BusinessRole "Architect"
E5. BusinessRole "SCM"
E6. Grouping "Github"
E7. BusinessProcess "Business Process"
E8. ApplicationComponent "Archi"
E9. BusinessObject "Model"
E10. ApplicationService "Source code repository" (di dalam E6)
E11. DataObject "Storage" (di dalam E6)
E12. BusinessProcess "Abort uncommitted changes" (di dalam E7)
E13. BusinessProcess "Committ changes" (di dalam E7)
E14. BusinessProcess "Publish changes" (di dalam E7)
E15. BusinessProcess "Add branch" (di dalam E7)
E16. BusinessProcess "Switch branch" (di dalam E7)
E17. BusinessProcess "Merge branch" (di dalam E7)
E18. BusinessProcess "Delete branch" (di dalam E7)
E19. Representation "Remote" (di dalam E6)
E20. Path "Internett"
E21. DataObject "Storage"
E22. Representation "Local"

Hubungan:
R1. Access dengan accessType=Write dari E4 ke E9
R2. Association dari E4 ke E8
R3. Assignment dari E4 ke E7
R4. Assignment dari E1 ke E4
R5. Assignment dari E1 ke E5
R6. Association dari E11 ke E19
R7. Access dengan accessType=Write dari E10 ke E11
R8. Access dengan accessType=Write dari E8 ke E21
R9. Access dengan accessType=Write dari E8 ke E9
R10. Realization dari E21 ke E9
R11. Association dari E21 ke E22
R12. Association dari E20 ke R17
R13. Realization dari E2 ke E8
R14. Assignment dari E3 ke E1
R15. Realization dari E3 ke E2
R16. Realization dari E3 ke E8
R17. Flow dari E7 ke E10 "push/pull"
R18. Association dari E7 ke E9
R19. Serving dari E5 ke E10
