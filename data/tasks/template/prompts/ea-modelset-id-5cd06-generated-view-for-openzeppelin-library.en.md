Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 22 relationships.
Title: Generated View for OpenZeppelin Library

Elements:
E1. Artifact "Contract Artifact"
E2. DataObject "Contract Data Object"
E3. BusinessService "Blockchain Business Service"
E4. BusinessRole "Network Operator Role"
E5. ApplicationComponent "Solidity Kernel"
E6. ApplicationInterface "Application Binary Interface"
E7. ApplicationService "Data Application Service"
E8. ApplicationComponent "OpenZeppelin Library"
E9. BusinessRole "Customer Business Role"
E10. BusinessEvent "Succesful Transaction Event"
E11. ApplicationComponent "Open Zeppelin Components"
E12. DataObject "SDK" (inside E11)
E13. BusinessProcess "Network Process Event Stream"
E14. BusinessRole "Business User"
E15. BusinessActor "Trading Channel"
E16. Node "Master Node"
E17. TechnologyService "Core Service"
E18. TechnologyService "Platform Capacity Service"

Relationships:
R1. Specialization from E8 to E5
R2. Composition from E8 to E11
R3. Serving from E5 to E6
R4. Access with accessType=Write from E5 to E1
R5. Flow from E4 to E10
R6. Serving from E4 to E3
R7. Assignment from E6 to E7
R8. Access with accessType=Write from E6 to E1
R9. Association from E7 to E4
R10. Access with accessType=Write from E7 to E2
R11. Serving from E7 to E13
R12. Triggering from E10 to E7
R13. Association from E1 to E2
R14. Serving from E3 to E9
R15. Access with accessType=Write from E3 to E2
R16. Assignment from E14 to E13
R17. Assignment from E15 to E9
R18. Assignment from E15 to E14
R19. Realization from E16 to E17
R20. Access with accessType=Write from E16 to E1
R21. Serving from E16 to E6
R22. Composition from E18 to E17
