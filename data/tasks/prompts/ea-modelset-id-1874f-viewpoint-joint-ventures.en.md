Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 16 relationships.
Title: Viewpoint: Joint Ventures

Elements:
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

Relationships:
R1. Composition from E1 to E4
R2. Composition from E1 to E2
R3. Serving from E13 to E8 "Used By"
R4. Composition from E13 to E18
R5. Serving from E14 to E8 "Frequented By"
R6. Specialization from E8 to E4
R7. Serving from E15 to E9 "Leased/Owned By"
R8. Specialization from E9 to E4
R9. Composition from E9 to E10
R10. Composition from E4 to E7
R11. Composition from E4 to E3
R12. Association from E19 to E15
R13. Association from E19 to E14
R14. Association from E19 to E18
R15. Specialization from E5 to E4
R16. Association from E5 to E6
