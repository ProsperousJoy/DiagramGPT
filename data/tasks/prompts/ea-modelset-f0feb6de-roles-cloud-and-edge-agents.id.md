Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 21 hubungan.
Judul: ROLES: Cloud and Edge Agents

Elemen:
E1. Representation "Legal Identity"
E2. Principle "Legal Accountability"
E3. ApplicationComponent "Agent"
E4. BusinessRole "Identity Owner"
E5. BusinessRole "Sovrin Entity"
E6. BusinessObject "Sovereign Domain"
E7. BusinessRole "Agent"
E8. BusinessRole "Other Entity"
E9. DataObject "Sovrin DID"
E10. BusinessRole "Entity"
E11. ApplicationComponent "Wallet"
E12. ApplicationComponent "Edge Agent"
E13. BusinessRole "Agent-to-Agent Protocol Layer Roles"
E14. ApplicationComponent "Cloud Agent"
E15. ApplicationService "(Cloud Agent) Service Endpoint"
E16. CommunicationNetwork "Sovrin Network"
E17. CommunicationNetwork "Another Network (other than Sovrin)"

Hubungan:
R1. Association dari E10 ke E16
R2. Association dari E10 ke E17
R3. Specialization dari E4 ke E5
R4. Association dari R3 ke E2
R5. Association dari E4 ke E6
R6. Specialization dari E5 ke E10
R7. Association dari R6 ke E9
R8. Association dari E5 ke E16
R9. Specialization dari E8 ke E10
R10. Association dari E8 ke E17
R11. Association dari E9 ke E16
R12. Aggregation dari E13 ke E7
R13. Association dari E3 ke E7
R14. Association dari E1 ke R3
R15. Association dari E6 ke E3
R16. Association dari E6 ke E11
R17. Serving dari E11 ke E14
R18. Serving dari E11 ke E12
R19. Serving dari E14 ke E7
R20. Serving dari E14 ke E15
R21. Serving dari E12 ke E7
