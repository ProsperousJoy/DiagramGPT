Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 50 elemen dan 41 hubungan.
Judul: 3.1. Architecture - Conceptual

Elemen:
E1. Container "Channels"
E2. ApplicationComponent "HeyBlue Mobile" (di dalam E1)
E3. ApplicationComponent "HeyBlue Web" (di dalam E1)
E4. Container "Social Network"
E5. Container "3rd Party Integration"
E6. ApplicationComponent "HeyBlue BFF Mobile" (di dalam E1)
E7. ApplicationComponent "HeyBlue BFF Web" (di dalam E1)
E8. ApplicationComponent "Twitter" (di dalam E4)
E9. ApplicationComponent "Facebook" (di dalam E4)
E10. ApplicationComponent "ID Validator Providers" (di dalam E5)
E11. Container "Exposition"
E12. ApplicationComponent "API Gateway" (di dalam E11)
E13. ApplicationInterface "/onboarding" (di dalam E12)
E14. ApplicationInterface "/scoring" (di dalam E12)
E15. ApplicationInterface "/interaction" (di dalam E12)
E16. ApplicationInterface "/qr" (di dalam E12)
E17. ApplicationInterface "/tracking" (di dalam E12)
E18. ApplicationInterface "/user" (di dalam E12)
E19. ApplicationInterface "/catalog" (di dalam E12)
E20. ApplicationInterface "/store" (di dalam E12)
E21. Container "Identity & Security Mgmt"
E22. Container "Core & Backend Services"
E23. ApplicationComponent "HeyBlue Core" (di dalam E22)
E24. ApplicationComponent "Mail Validator" (di dalam E21)
E25. ApplicationComponent "HeyBlue Content Manager Service" (di dalam E23)
E26. ApplicationComponent "HeyBlue Onboarding Service" (di dalam E23)
E27. ApplicationComponent "HeyBlue Scoring" (di dalam E23)
E28. ApplicationComponent "HeyBlue QR Interaction" (di dalam E23)
E29. ApplicationComponent "HeyBlue Catalog Service" (di dalam E25)
E30. ApplicationComponent "HeyBlue Store Service" (di dalam E25)
E31. ApplicationComponent "ID Validator" (di dalam E21)
E32. ApplicationComponent "HeyBlue Tracking & Notification" (di dalam E23)
E33. ApplicationComponent "HeyBlue Content Manager" (di dalam E25)
E34. ApplicationComponent "HeyBlue User Catalog" (di dalam E23)
E35. ApplicationComponent "Device Registrator" (di dalam E21)
E36. ApplicationComponent "HeyBlue Business Rules" (di dalam E23)
E37. DataObject "event streams" (di dalam E23)
E38. ApplicationComponent "Identity Manager" (di dalam E21)
E39. ApplicationComponent "HeyBlue User Service" (di dalam E23)
E40. Container "Enterprise"
E41. Container "Data Services"
E42. Label "This view represents the general conceptual proposed architecture, identifying: - Architecture layers and domains - Main applications with their components and APIs - Major relations and dependencies between the elements - Cross and support systems for the entire architecture"
E43. ApplicationComponent "CI/CD engine" (di dalam E40)
E44. ApplicationComponent "Code repository" (di dalam E40)
E45. ApplicationComponent "Finance / Treasury" (di dalam E40)
E46. ApplicationComponent "Analytics" (di dalam E41)
E47. ApplicationComponent "Gsuite" (di dalam E40)
E48. ApplicationComponent "Zoho" (di dalam E40)
E49. ApplicationComponent "Mailing" (di dalam E40)
E50. ApplicationComponent "HeyBlue Archive" (di dalam E41)

Hubungan:
R1. Serving dari E12 ke E7
R2. Serving dari E12 ke E6
R3. Serving dari E10 ke E31 "validate usr"
R4. Serving dari E6 ke E2
R5. Serving dari E7 ke E3
R6. Realization dari E27 ke E14
R7. Access dengan accessType=Write dari E27 ke E37 "new trx"
R8. Realization dari E27 ke E15
R9. Realization dari E39 ke E18
R10. Access dengan accessType=Read dari E39 ke E37
R11. Serving dari E34 ke E26 "validate usr"
R12. Realization dari E26 ke E13
R13. Access dengan accessType=Write dari E26 ke E37 "new usr"
R14. Serving dari E36 ke E27
R15. Access dengan accessType=Read dari E36 ke E37
R16. Serving dari E36 ke E30
R17. Serving dari E36 ke E29
R18. Realization dari E29 ke E19
R19. Serving dari E29 ke E30
R20. Realization dari E30 ke E20
R21. Serving dari E33 ke E29
R22. Serving dari E33 ke E30
R23. Realization dari E28 ke E16
R24. Serving dari E28 ke E27
R25. Realization dari E32 ke E17
R26. Serving dari E32 ke E27
R27. Serving dari E44 ke E43
R28. Serving dari E49 ke E46
R29. Serving dari E49 ke E23
R30. Serving dari E49 ke E24
R31. Serving dari E31 ke E34 "validate usr"
R32. Serving dari E24 ke E26 "validate mail"
R33. Serving dari E35 ke E26 "device enrollment"
R34. Serving dari E38 ke E6
R35. Serving dari E38 ke E7
R36. Access dengan accessType=Read dari E50 ke E37
R37. Serving dari E50 ke E46
R38. Serving dari E50 ke E45
R39. Serving dari E46 ke E45
R40. Serving dari E8 ke E6
R41. Serving dari E9 ke E6
