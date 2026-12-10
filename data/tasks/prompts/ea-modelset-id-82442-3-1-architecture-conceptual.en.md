Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 50 elements and 41 relationships.
Title: 3.1. Architecture - Conceptual

Elements:
E1. Container "Channels"
E2. ApplicationComponent "HeyBlue Mobile" (inside E1)
E3. ApplicationComponent "HeyBlue Web" (inside E1)
E4. Container "Social Network"
E5. Container "3rd Party Integration"
E6. ApplicationComponent "HeyBlue BFF Mobile" (inside E1)
E7. ApplicationComponent "HeyBlue BFF Web" (inside E1)
E8. ApplicationComponent "Twitter" (inside E4)
E9. ApplicationComponent "Facebook" (inside E4)
E10. ApplicationComponent "ID Validator Providers" (inside E5)
E11. Container "Exposition"
E12. ApplicationComponent "API Gateway" (inside E11)
E13. ApplicationInterface "/onboarding" (inside E12)
E14. ApplicationInterface "/scoring" (inside E12)
E15. ApplicationInterface "/interaction" (inside E12)
E16. ApplicationInterface "/qr" (inside E12)
E17. ApplicationInterface "/tracking" (inside E12)
E18. ApplicationInterface "/user" (inside E12)
E19. ApplicationInterface "/catalog" (inside E12)
E20. ApplicationInterface "/store" (inside E12)
E21. Container "Identity & Security Mgmt"
E22. Container "Core & Backend Services"
E23. ApplicationComponent "HeyBlue Core" (inside E22)
E24. ApplicationComponent "Mail Validator" (inside E21)
E25. ApplicationComponent "HeyBlue Content Manager Service" (inside E23)
E26. ApplicationComponent "HeyBlue Onboarding Service" (inside E23)
E27. ApplicationComponent "HeyBlue Scoring" (inside E23)
E28. ApplicationComponent "HeyBlue QR Interaction" (inside E23)
E29. ApplicationComponent "HeyBlue Catalog Service" (inside E25)
E30. ApplicationComponent "HeyBlue Store Service" (inside E25)
E31. ApplicationComponent "ID Validator" (inside E21)
E32. ApplicationComponent "HeyBlue Tracking & Notification" (inside E23)
E33. ApplicationComponent "HeyBlue Content Manager" (inside E25)
E34. ApplicationComponent "HeyBlue User Catalog" (inside E23)
E35. ApplicationComponent "Device Registrator" (inside E21)
E36. ApplicationComponent "HeyBlue Business Rules" (inside E23)
E37. DataObject "event streams" (inside E23)
E38. ApplicationComponent "Identity Manager" (inside E21)
E39. ApplicationComponent "HeyBlue User Service" (inside E23)
E40. Container "Enterprise"
E41. Container "Data Services"
E42. Label "This view represents the general conceptual proposed architecture, identifying: - Architecture layers and domains - Main applications with their components and APIs - Major relations and dependencies between the elements - Cross and support systems for the entire architecture"
E43. ApplicationComponent "CI/CD engine" (inside E40)
E44. ApplicationComponent "Code repository" (inside E40)
E45. ApplicationComponent "Finance / Treasury" (inside E40)
E46. ApplicationComponent "Analytics" (inside E41)
E47. ApplicationComponent "Gsuite" (inside E40)
E48. ApplicationComponent "Zoho" (inside E40)
E49. ApplicationComponent "Mailing" (inside E40)
E50. ApplicationComponent "HeyBlue Archive" (inside E41)

Relationships:
R1. Serving from E12 to E7
R2. Serving from E12 to E6
R3. Serving from E10 to E31 "validate usr"
R4. Serving from E6 to E2
R5. Serving from E7 to E3
R6. Realization from E27 to E14
R7. Access with accessType=Write from E27 to E37 "new trx"
R8. Realization from E27 to E15
R9. Realization from E39 to E18
R10. Access with accessType=Read from E39 to E37
R11. Serving from E34 to E26 "validate usr"
R12. Realization from E26 to E13
R13. Access with accessType=Write from E26 to E37 "new usr"
R14. Serving from E36 to E27
R15. Access with accessType=Read from E36 to E37
R16. Serving from E36 to E30
R17. Serving from E36 to E29
R18. Realization from E29 to E19
R19. Serving from E29 to E30
R20. Realization from E30 to E20
R21. Serving from E33 to E29
R22. Serving from E33 to E30
R23. Realization from E28 to E16
R24. Serving from E28 to E27
R25. Realization from E32 to E17
R26. Serving from E32 to E27
R27. Serving from E44 to E43
R28. Serving from E49 to E46
R29. Serving from E49 to E23
R30. Serving from E49 to E24
R31. Serving from E31 to E34 "validate usr"
R32. Serving from E24 to E26 "validate mail"
R33. Serving from E35 to E26 "device enrollment"
R34. Serving from E38 to E6
R35. Serving from E38 to E7
R36. Access with accessType=Read from E50 to E37
R37. Serving from E50 to E46
R38. Serving from E50 to E45
R39. Serving from E46 to E45
R40. Serving from E8 to E6
R41. Serving from E9 to E6
