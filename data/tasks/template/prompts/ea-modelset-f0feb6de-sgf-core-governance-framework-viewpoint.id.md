Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 45 elemen dan 64 hubungan.
Judul: SGF: Core Governance Framework Viewpoint

Elemen:
E1. BusinessObject "Governance Authority Credential"
E2. BusinessRole "Individual [GDPR: Data Subject]*"
E3. BusinessRole "Trust Anchor"
E4. BusinessRole "(Sovrin) Governance Authority*"
E5. BusinessRole "Organization*"
E6. BusinessRole "Credential Registry"
E7. BusinessRole "Trustee"
E8. BusinessRole "Developer"
E9. Principle "Legal Accountability"
E10. Representation "Purpose"
E11. Representation "Controlled Document"
E12. BusinessRole "Transaction Endorser"
E13. BusinessRole "Founding Steward"
E14. Contract "Sovrin Founding Steward Agreement"
E15. ApplicationComponent "Agent"
E16. BusinessRole "Identity Owner"
E17. Representation "Sovrin Governance Framework Master Document"
E18. BusinessRole "Transaction Author"
E19. BusinessRole "Steward"
E20. BusinessRole "Sovrin Entity"
E21. BusinessObject "Sovereign Domain"
E22. BusinessRole "Agent"
E23. Representation "Natural Person"
E24. BusinessRole "Governance Frameworks Layer Roles"
E25. Representation "Master Document"
E26. DataObject "Sovrin DID"
E27. BusinessRole "Sovrin Ledger Layer Roles"
E28. BusinessRole "Credential Exchange Layer Roles"
E29. ApplicationComponent "Vault"
E30. BusinessRole "Group"
E31. BusinessRole "Entity"
E32. ApplicationComponent "Wallet"
E33. Representation "Sovrin Web of Trust Framework"
E34. Representation "Sovrin Governance Framework (SGF)"
E35. BusinessRole "Sovrin Infrastructure Roles"
E36. BusinessRole "Agent-to-Agent Protocol Layer Roles"
E37. BusinessRole "Sovrin Board of Trustees"
E38. BusinessRole "Sovrin Trustee"
E39. DataObject "Connection"
E40. BusinessActor "Sovrin Community"
E41. BusinessActor "Sovrin Foundation"
E42. BusinessActor "Sovrin Governing Body"
E43. BusinessCollaboration "Sovrin Infrastructure"
E44. CommunicationNetwork "Sovrin Network"
E45. TechnologyCollaboration "Sovrin Ledger"

Hubungan:
R1. Association dari E31 ke E44
R2. Specialization dari E16 ke E20
R3. Association dari R2 ke E9
R4. Association dari E16 ke E21
R5. Serving dari E16 ke E40
R6. Specialization dari E3 ke E16
R7. Specialization dari E4 ke E16
R8. Association dari E4 ke E44
R9. Specialization dari E20 ke E31
R10. Association dari R9 ke E26
R11. Association dari E20 ke E44
R12. Association dari E44 ke E34
R13. Specialization dari E2 ke E16
R14. Association dari R13 ke E23
R15. Specialization dari E5 ke E30
R16. Specialization dari E5 ke E16
R17. Specialization dari E8 ke E2
R18. Specialization dari E8 ke E5
R19. Association dari E26 ke E44
R20. Specialization dari E13 ke E19
R21. Association dari E13 ke E14
R22. Specialization dari E19 ke E5
R23. Association dari E14 ke E44
R24. Aggregation dari E30 ke E31
R25. Association dari R24 ke E39
R26. Aggregation dari E35 ke E27
R27. Aggregation dari E35 ke E24
R28. Aggregation dari E35 ke E28
R29. Aggregation dari E35 ke E36
R30. Association dari E35 ke E44
R31. Aggregation dari E27 ke E19
R32. Aggregation dari E27 ke E12
R33. Aggregation dari E27 ke E18
R34. Aggregation dari E36 ke E8
R35. Aggregation dari E36 ke E22
R36. Aggregation dari E24 ke E4
R37. Aggregation dari E24 ke E3
R38. Aggregation dari E24 ke E6
R39. Assignment dari E41 ke E27
R40. Composition dari E41 ke E42
R41. Assignment dari E41 ke E4
R42. Association dari R41 ke E33
R43. Association dari R41 ke E34
R44. Specialization dari E18 ke E31
R45. Specialization dari E12 ke E16
R46. Association dari E15 ke E22
R47. Aggregation dari E34 ke E17
R48. Association dari E34 ke E37
R49. Aggregation dari E17 ke E11
R50. Composition dari E17 ke E10
R51. Specialization dari E17 ke E25
R52. Association dari E21 ke E15
R53. Association dari E21 ke E29
R54. Association dari E21 ke E32
R55. Serving dari E37 ke E41 "Governance"
R56. Composition dari E37 ke E38
R57. Aggregation dari E37 ke E2
R58. Association dari E40 ke E34
R59. Association dari E43 ke E45
R60. Association dari E43 ke E44
R61. Association dari E43 ke E33
R62. Association dari E43 ke E34
R63. Association dari E43 ke E41
R64. Specialization dari E7 ke E16
