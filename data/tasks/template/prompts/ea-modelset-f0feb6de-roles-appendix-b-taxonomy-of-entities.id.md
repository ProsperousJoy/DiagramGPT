Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 21 hubungan.
Judul: ROLES: Appendix B - Taxonomy of Entities

Elemen:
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

Hubungan:
R1. Association dari E15 ke E16
R2. Association dari E15 ke E17
R3. Specialization dari E10 ke E12
R4. Association dari R3 ke E9
R5. Specialization dari E12 ke E15
R6. Association dari R5 ke E14
R7. Association dari E12 ke E16
R8. Specialization dari E5 ke E12
R9. Association dari E5 ke E7
R10. Specialization dari E13 ke E15
R11. Association dari E13 ke E17
R12. Association dari E14 ke E16
R13. Association dari E8 ke R3
R14. Specialization dari E7 ke E10
R15. Specialization dari E7 ke E11
R16. Association dari E6 ke R9
R17. Specialization dari E4 ke E5
R18. Specialization dari E3 ke E5
R19. Specialization dari E1 ke E3
R20. Specialization dari E2 ke E3
R21. Specialization dari E11 ke E10
