Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 37 elemen dan 55 hubungan.
Judul: ROLES: Core Functional Roles Viewpoint

Elemen:
E1. BusinessActor "Subject"
E2. BusinessActor "Verifier"
E3. BusinessActor "Insurer"
E4. BusinessActor "Issuer"
E5. BusinessActor "Holder"
E6. BusinessObject "Governance Authority Credential"
E7. Contract "Insurance"
E8. BusinessRole "Thing"
E9. BusinessRole "Subject"
E10. BusinessRole "Verifier"
E11. BusinessRole "Insurer"
E12. BusinessRole "Issuer"
E13. BusinessRole "Holder"
E14. BusinessRole "Prover"
E15. BusinessRole "Trust Anchor"
E16. BusinessRole "Other Governance Authority"
E17. BusinessRole "(Sovrin) Governance Authority*"
E18. BusinessObject "Thing Controller Credential"
E19. BusinessRole "Thing Controller"
E20. BusinessRole "Credential Registry"
E21. BusinessRole "Relying Party"
E22. Representation "Legal Identity"
E23. BusinessObject "Trust Anchor Credential"
E24. Principle "Legal Accountability"
E25. Contract "Sovrin Founding Steward Agreement"
E26. BusinessRole "Identity Owner"
E27. BusinessRole "Sovrin Entity"
E28. BusinessRole "Governance Frameworks Layer Roles"
E29. BusinessRole "Other Entity"
E30. DataObject "Sovrin DID"
E31. BusinessRole "Credential Exchange Layer Roles"
E32. BusinessRole "Entity"
E33. BusinessRole "Sovrin Infrastructure Roles"
E34. DataObject "Connection"
E35. BusinessActor "Sovrin Community"
E36. CommunicationNetwork "Sovrin Network"
E37. CommunicationNetwork "Another Network (other than Sovrin)"

Hubungan:
R1. Specialization dari E12 ke E32
R2. Specialization dari E12 ke E27
R3. Association dari E32 ke E36
R4. Association dari E32 ke E37
R5. Specialization dari E13 ke E27
R6. Specialization dari E26 ke E27
R7. Association dari R6 ke E24
R8. Serving dari E26 ke E35
R9. Specialization dari E15 ke E26
R10. Specialization dari E15 ke E12
R11. Association dari R10 ke E23
R12. Specialization dari E9 ke E32
R13. Specialization dari E17 ke E26
R14. Flow dari E17 ke E16
R15. Association dari R14 ke E6
R16. Association dari E17 ke E36
R17. Specialization dari E27 ke E32
R18. Association dari R17 ke E30
R19. Association dari E27 ke E36
R20. Specialization dari E8 ke E27
R21. Association dari E8 ke E19
R22. Specialization dari E29 ke E32
R23. Association dari E29 ke E37
R24. Specialization dari E14 ke E27
R25. Specialization dari E14 ke E13
R26. Specialization dari E10 ke E27
R27. Specialization dari E10 ke E21
R28. Aggregation dari E31 ke E12
R29. Aggregation dari E31 ke E13
R30. Aggregation dari E31 ke E14
R31. Aggregation dari E31 ke E10
R32. Aggregation dari E31 ke E11
R33. Aggregation dari E31 ke E9
R34. Flow dari E11 ke E12
R35. Association dari R34 ke E7
R36. Association dari E30 ke E36
R37. Association dari E25 ke E36
R38. Association dari E16 ke E37
R39. Assignment dari E1 ke E9
R40. Assignment dari E4 ke E12
R41. Flow dari E4 ke E5
R42. Assignment dari E5 ke E13
R43. Assignment dari E5 ke E14
R44. Assignment dari E2 ke E10
R45. Assignment dari E3 ke E11
R46. Aggregation dari E33 ke E28
R47. Aggregation dari E33 ke E31
R48. Association dari E33 ke E36
R49. Aggregation dari E28 ke E17
R50. Aggregation dari E28 ke E15
R51. Aggregation dari E28 ke E20
R52. Association dari E22 ke R6
R53. Specialization dari E21 ke E32
R54. Specialization dari E19 ke E26
R55. Association dari E18 ke R21
