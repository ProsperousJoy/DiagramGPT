Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 19 relationships.
Title: Archi Collaboration (GIT flow)

Elements:
E1. BusinessActor "User"
E2. SystemSoftware "Java"
E3. Device "Laptop"
E4. BusinessRole "Architect"
E5. BusinessRole "SCM"
E6. Grouping "Github"
E7. BusinessProcess "Business Process"
E8. ApplicationComponent "Archi"
E9. BusinessObject "Model"
E10. ApplicationService "Source code repository" (inside E6)
E11. DataObject "Storage" (inside E6)
E12. BusinessProcess "Abort uncommitted changes" (inside E7)
E13. BusinessProcess "Committ changes" (inside E7)
E14. BusinessProcess "Publish changes" (inside E7)
E15. BusinessProcess "Add branch" (inside E7)
E16. BusinessProcess "Switch branch" (inside E7)
E17. BusinessProcess "Merge branch" (inside E7)
E18. BusinessProcess "Delete branch" (inside E7)
E19. Representation "Remote" (inside E6)
E20. Path "Internett"
E21. DataObject "Storage"
E22. Representation "Local"

Relationships:
R1. Access with accessType=Write from E4 to E9
R2. Association from E4 to E8
R3. Assignment from E4 to E7
R4. Assignment from E1 to E4
R5. Assignment from E1 to E5
R6. Association from E11 to E19
R7. Access with accessType=Write from E10 to E11
R8. Access with accessType=Write from E8 to E21
R9. Access with accessType=Write from E8 to E9
R10. Realization from E21 to E9
R11. Association from E21 to E22
R12. Association from E20 to R17
R13. Realization from E2 to E8
R14. Assignment from E3 to E1
R15. Realization from E3 to E2
R16. Realization from E3 to E8
R17. Flow from E7 to E10 "push/pull"
R18. Association from E7 to E9
R19. Serving from E5 to E10
