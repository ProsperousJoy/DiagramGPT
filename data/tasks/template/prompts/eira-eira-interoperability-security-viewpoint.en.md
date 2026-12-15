Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 49 elements and 26 relationships.
Title: Interoperability Security viewpoint

Elements:
E1. Container "Legal view"
E2. Container "Technical view - application"
E3. ApplicationComponent "Interoperable Digital Solution" (inside E2)
E4. CourseOfAction "Public Policy" (inside E1)
E5. ApplicationInterface "Human Interface" (inside E3)
E6. ApplicationInterface "Machine to Machine Interface" (inside E3)
E7. Container "Organisational View"
E8. ApplicationComponent "Shared Platform" (inside E2)
E9. Container "Trust Enablers" (inside E8)
E10. Container "Application Security Enablers" (inside E8)
E11. BusinessObject "Security Governance" (inside E7)
E12. ApplicationService "Firewall Service" (inside E10)
E13. ApplicationService "Audit Service" (inside E10)
E14. ApplicationService "e-Signature Creation Service" (inside E9)
E15. ApplicationService "e-Seal Creation Service" (inside E9)
E16. ApplicationService "e-Timestamp Creation Service" (inside E9)
E17. ApplicationService "Integrity Verification Service" (inside E9)
E18. BusinessObject "Security Framework" (inside E7)
E19. ApplicationComponent "Firewall Component" (inside E10)
E20. ApplicationComponent "Audit Component" (inside E10)
E21. ApplicationService "e-Signature Verification and Validation Service" (inside E9)
E22. ApplicationService "e-Seal Verification and Validation Service" (inside E9)
E23. ApplicationService "e-Timestamp Verification and Validation Service" (inside E9)
E24. ApplicationService "e-Signature Preservation Service" (inside E9)
E25. ApplicationService "e-Seal Preservation Service" (inside E9)
E26. ApplicationService "Registered Electronic Delivery Service" (inside E9)
E27. ApplicationComponent "Trust Service Provisioning Component" (inside E9)
E28. Container "Semantic view"
E29. BusinessObject "Security Policy" (inside E28)
E30. Container "Identification and Access Enablers" (inside E8)
E31. Container "Data Exchange Enablers" (inside E8)
E32. ApplicationService "Authentication Service" (inside E30)
E33. ApplicationService "Request Validation Service" (inside E30)
E34. ApplicationService "Registration Service" (inside E30)
E35. DataObject "Directory" (inside E30)
E36. ApplicationService "Access Management Service" (inside E30)
E37. ApplicationService "Data Exchange Service" (inside E31)
E38. Container "EIF Underlying Principles view"
E39. ApplicationComponent "Data Exchange Component" (inside E31)
E40. BusinessObject "Interoperability Specification" (inside E38)
E41. ApplicationComponent "Identification Component" (inside E30)
E42. ApplicationComponent "Access Management Component" (inside E30)
E43. Principle "EIF Principle" (inside E38)
E44. Container "Technical view - Infrastructure"
E45. Location "Outsourcing Facility" (inside E44)
E46. Location "On-premises Facility" (inside E44)
E47. Node "Back-end Firewall" (inside E46)
E48. Node "Extranet Firewall" (inside E46)
E49. Principle "Security and privacy" (inside E38)

Relationships:
R1. Association from E18 to E29 "influences"
R2. Association from E11 to E18
R3. Composition from E3 to E8
R4. Realization from E27 to E15
R5. Realization from E27 to E25
R6. Realization from E27 to E22
R7. Realization from E27 to E14
R8. Realization from E27 to E24
R9. Realization from E27 to E21
R10. Realization from E27 to E16
R11. Realization from E27 to E23
R12. Realization from E27 to E26
R13. Realization from E27 to E17
R14. Realization from E20 to E13
R15. Realization from E19 to E12
R16. Access with accessType=Write from E36 to E35
R17. Realization from E42 to E36
R18. Realization from E41 to E32
R19. Realization from E41 to E34
R20. Realization from E41 to E33
R21. Access with accessType=Write from E32 to E35
R22. Access with accessType=Write from E34 to E35
R23. Access with accessType=Write from E33 to E35
R24. Realization from E39 to E37
R25. Specialization from E49 to E43
R26. Realization from E40 to E43
