Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 16 hubungan.
Judul: Viewpoint: Joint Ventures

Elemen:
E1. BusinessCollaboration "Opportunity-specific Joint Venture"
E2. BusinessRole "Joint Venture Prime Lead"
E3. BusinessRole "Project Manager"
E4. BusinessCollaboration "Autonomous Business"
E5. BusinessCollaboration "Service or Product Consumer Organization"
E6. BusinessRole "Need Representative"
E7. BusinessRole "Partner Manager"
E8. BusinessCollaboration "Business-encapsulated Service Provider"
E9. BusinessCollaboration "Business-encapsulated Product Provider"
E10. BusinessRole "Product Owner"
E11. BusinessRole "Expert Consultant"
E12. BusinessRole "Marketing Collateral Artist"
E13. Location "Corporate Facility"
E14. Location "Arbitrary Work Site or Device"
E15. Location "Manufacturing Site"
E16. BusinessRole "Software Developer"
E17. BusinessRole "Product Engineer"
E18. Location "Team Room"
E19. CommunicationNetwork "Modern Public Internet"

Hubungan:
R1. Composition dari E1 ke E4
R2. Composition dari E1 ke E2
R3. Serving dari E13 ke E8 "Used By"
R4. Composition dari E13 ke E18
R5. Serving dari E14 ke E8 "Frequented By"
R6. Specialization dari E8 ke E4
R7. Serving dari E15 ke E9 "Leased/Owned By"
R8. Specialization dari E9 ke E4
R9. Composition dari E9 ke E10
R10. Composition dari E4 ke E7
R11. Composition dari E4 ke E3
R12. Association dari E19 ke E15
R13. Association dari E19 ke E14
R14. Association dari E19 ke E18
R15. Specialization dari E5 ke E4
R16. Association dari E5 ke E6
