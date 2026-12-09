Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 22 hubungan.
Judul: Generated View for OpenZeppelin Library

Elemen:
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
E12. DataObject "SDK" (di dalam E11)
E13. BusinessProcess "Network Process Event Stream"
E14. BusinessRole "Business User"
E15. BusinessActor "Trading Channel"
E16. Node "Master Node"
E17. TechnologyService "Core Service"
E18. TechnologyService "Platform Capacity Service"

Hubungan:
R1. Specialization dari E8 ke E5
R2. Composition dari E8 ke E11
R3. Serving dari E5 ke E6
R4. Access dengan accessType=Write dari E5 ke E1
R5. Flow dari E4 ke E10
R6. Serving dari E4 ke E3
R7. Assignment dari E6 ke E7
R8. Access dengan accessType=Write dari E6 ke E1
R9. Association dari E7 ke E4
R10. Access dengan accessType=Write dari E7 ke E2
R11. Serving dari E7 ke E13
R12. Triggering dari E10 ke E7
R13. Association dari E1 ke E2
R14. Serving dari E3 ke E9
R15. Access dengan accessType=Write dari E3 ke E2
R16. Assignment dari E14 ke E13
R17. Assignment dari E15 ke E9
R18. Assignment dari E15 ke E14
R19. Realization dari E16 ke E17
R20. Access dengan accessType=Write dari E16 ke E1
R21. Serving dari E16 ke E6
R22. Composition dari E18 ke E17
