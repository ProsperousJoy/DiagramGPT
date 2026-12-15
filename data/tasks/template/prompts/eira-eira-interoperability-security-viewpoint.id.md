Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 49 elemen dan 26 hubungan.
Judul: Interoperability Security viewpoint

Elemen:
E1. Container "Legal view"
E2. Container "Technical view - application"
E3. ApplicationComponent "Interoperable Digital Solution" (di dalam E2)
E4. CourseOfAction "Public Policy" (di dalam E1)
E5. ApplicationInterface "Human Interface" (di dalam E3)
E6. ApplicationInterface "Machine to Machine Interface" (di dalam E3)
E7. Container "Organisational View"
E8. ApplicationComponent "Shared Platform" (di dalam E2)
E9. Container "Trust Enablers" (di dalam E8)
E10. Container "Application Security Enablers" (di dalam E8)
E11. BusinessObject "Security Governance" (di dalam E7)
E12. ApplicationService "Firewall Service" (di dalam E10)
E13. ApplicationService "Audit Service" (di dalam E10)
E14. ApplicationService "e-Signature Creation Service" (di dalam E9)
E15. ApplicationService "e-Seal Creation Service" (di dalam E9)
E16. ApplicationService "e-Timestamp Creation Service" (di dalam E9)
E17. ApplicationService "Integrity Verification Service" (di dalam E9)
E18. BusinessObject "Security Framework" (di dalam E7)
E19. ApplicationComponent "Firewall Component" (di dalam E10)
E20. ApplicationComponent "Audit Component" (di dalam E10)
E21. ApplicationService "e-Signature Verification and Validation Service" (di dalam E9)
E22. ApplicationService "e-Seal Verification and Validation Service" (di dalam E9)
E23. ApplicationService "e-Timestamp Verification and Validation Service" (di dalam E9)
E24. ApplicationService "e-Signature Preservation Service" (di dalam E9)
E25. ApplicationService "e-Seal Preservation Service" (di dalam E9)
E26. ApplicationService "Registered Electronic Delivery Service" (di dalam E9)
E27. ApplicationComponent "Trust Service Provisioning Component" (di dalam E9)
E28. Container "Semantic view"
E29. BusinessObject "Security Policy" (di dalam E28)
E30. Container "Identification and Access Enablers" (di dalam E8)
E31. Container "Data Exchange Enablers" (di dalam E8)
E32. ApplicationService "Authentication Service" (di dalam E30)
E33. ApplicationService "Request Validation Service" (di dalam E30)
E34. ApplicationService "Registration Service" (di dalam E30)
E35. DataObject "Directory" (di dalam E30)
E36. ApplicationService "Access Management Service" (di dalam E30)
E37. ApplicationService "Data Exchange Service" (di dalam E31)
E38. Container "EIF Underlying Principles view"
E39. ApplicationComponent "Data Exchange Component" (di dalam E31)
E40. BusinessObject "Interoperability Specification" (di dalam E38)
E41. ApplicationComponent "Identification Component" (di dalam E30)
E42. ApplicationComponent "Access Management Component" (di dalam E30)
E43. Principle "EIF Principle" (di dalam E38)
E44. Container "Technical view - Infrastructure"
E45. Location "Outsourcing Facility" (di dalam E44)
E46. Location "On-premises Facility" (di dalam E44)
E47. Node "Back-end Firewall" (di dalam E46)
E48. Node "Extranet Firewall" (di dalam E46)
E49. Principle "Security and privacy" (di dalam E38)

Hubungan:
R1. Association dari E18 ke E29 "influences"
R2. Association dari E11 ke E18
R3. Composition dari E3 ke E8
R4. Realization dari E27 ke E15
R5. Realization dari E27 ke E25
R6. Realization dari E27 ke E22
R7. Realization dari E27 ke E14
R8. Realization dari E27 ke E24
R9. Realization dari E27 ke E21
R10. Realization dari E27 ke E16
R11. Realization dari E27 ke E23
R12. Realization dari E27 ke E26
R13. Realization dari E27 ke E17
R14. Realization dari E20 ke E13
R15. Realization dari E19 ke E12
R16. Access dengan accessType=Write dari E36 ke E35
R17. Realization dari E42 ke E36
R18. Realization dari E41 ke E32
R19. Realization dari E41 ke E34
R20. Realization dari E41 ke E33
R21. Access dengan accessType=Write dari E32 ke E35
R22. Access dengan accessType=Write dari E34 ke E35
R23. Access dengan accessType=Write dari E33 ke E35
R24. Realization dari E39 ke E37
R25. Specialization dari E49 ke E43
R26. Realization dari E40 ke E43
