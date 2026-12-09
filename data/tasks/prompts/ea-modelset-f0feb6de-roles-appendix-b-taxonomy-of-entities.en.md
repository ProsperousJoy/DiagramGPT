Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 21 relationships.
Title: ROLES: Appendix B - Taxonomy of Entities

Elements:
E1. BusinessRole "Active Thing"
E2. BusinessRole "Passive Thing"
E3. BusinessRole "Man-Made Thing"
E4. BusinessRole "Natural Thing"
E5. BusinessRole "Thing"
E6. BusinessObject "Thing Controller Credential"
E7. BusinessRole "Thing Controller"
E8. Representation "Legal Identity"
E9. Principle "Legal Accountability"
E10. BusinessRole "Identity Owner"
E11. BusinessRole "Controller"
E12. BusinessRole "Sovrin Entity"
E13. BusinessRole "Other Entity"
E14. DataObject "Sovrin DID"
E15. BusinessRole "Entity"
E16. CommunicationNetwork "Sovrin Network"
E17. CommunicationNetwork "Another Network (other than Sovrin)"

Relationships:
R1. Association from E15 to E16
R2. Association from E15 to E17
R3. Specialization from E10 to E12
R4. Association from R3 to E9
R5. Specialization from E12 to E15
R6. Association from R5 to E14
R7. Association from E12 to E16
R8. Specialization from E5 to E12
R9. Association from E5 to E7
R10. Specialization from E13 to E15
R11. Association from E13 to E17
R12. Association from E14 to E16
R13. Association from E8 to R3
R14. Specialization from E7 to E10
R15. Specialization from E7 to E11
R16. Association from E6 to R9
R17. Specialization from E4 to E5
R18. Specialization from E3 to E5
R19. Specialization from E1 to E3
R20. Specialization from E2 to E3
R21. Specialization from E11 to E10
