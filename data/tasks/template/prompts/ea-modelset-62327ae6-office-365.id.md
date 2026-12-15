Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 49 elemen dan 42 hubungan.
Judul: Office 365

Elemen:
E1. Label "PSA 2: Office 365"
E2. BusinessService "Personnel administration"
E3. BusinessService "Access facilities"
E4. BusinessService "Provide access to ICT"
E5. BusinessService "Provide video conferencing for workplace"
E6. BusinessService "Supply chat function"
E7. BusinessService "Deliver email function"
E8. BusinessService "Provide global address book"
E9. BusinessService "Deliver electronic agenda"
E10. BusinessService "Deliver team site"
E11. BusinessService "Supply document library"
E12. BusinessService "Guarantee continuity"
E13. BusinessFunction "Conservation"
E14. BusinessFunction "Personnel administration"
E15. BusinessFunction "IAM"
E16. BusinessFunction "Account and group management"
E17. BusinessProcess "Self-service SharePoint"
E18. BusinessProcess "License management" (di dalam E13)
E19. BusinessProcess "Delivery workplace"
E20. BusinessProcess "Employment" (di dalam E14)
E21. BusinessProcess "User provisioning" (di dalam E15)
E22. BusinessFunction "Create account" (di dalam E16)
E23. BusinessProcess "Capacity management" (di dalam E13)
E24. BusinessProcess "Access exchange"
E25. BusinessProcess "Distribution Outlook client" (di dalam E24)
E26. BusinessProcess "User provisioning Exchange" (di dalam E24)
E27. BusinessProcess "Termination of employment" (di dalam E14)
E28. BusinessProcess "User deprovisioning" (di dalam E15)
E29. BusinessFunction "Deactivate account" (di dalam E16)
E30. BusinessProcess "Distribute chat application"
E31. BusinessProcess "Function change" (di dalam E14)
E32. BusinessProcess "Authorization management" (di dalam E15)
E33. BusinessFunction "Assign application rights" (di dalam E16)
E34. ApplicationFunction "HR registration"
E35. ApplicationFunction "Identity provisioning"
E36. ApplicationFunction "Access management"
E37. ApplicationFunction "Account administration"
E38. ApplicationFunction "Groups administration"
E39. ApplicationFunction "Application distribution Office"
E40. ApplicationFunction "Manage user profiles"
E41. ApplicationFunction "Site management SharePoint"
E42. ApplicationFunction "Exchange management"
E43. ApplicationFunction "Skype4-Business management"
E44. ApplicationCollaboration "AD synchronisation"
E45. ApplicationComponent "Active Directory local"
E46. ApplicationComponent "Azure AD"
E47. ApplicationComponent "Tenant management Office 365"
E48. ApplicationComponent "App-V/ThinApp"
E49. ApplicationComponent "SCCM"

Hubungan:
R1. Serving dari E14 ke E34
R2. Realization dari E14 ke E2
R3. Triggering dari E20 ke E21
R4. Triggering dari E27 ke E28
R5. Triggering dari E31 ke E32
R6. Serving dari E15 ke E36
R7. Realization dari E15 ke E3
R8. Serving dari E15 ke E35
R9. Triggering dari E21 ke E22
R10. Triggering dari E28 ke E29
R11. Triggering dari E32 ke E24
R12. Triggering dari E32 ke E30
R13. Triggering dari E32 ke E33
R14. Realization dari E16 ke E4
R15. Serving dari E22 ke E37
R16. Serving dari E29 ke E37
R17. Serving dari E33 ke E38
R18. Realization dari E19 ke E5
R19. Serving dari E30 ke E38
R20. Serving dari E30 ke E41
R21. Serving dari E30 ke E39
R22. Realization dari E30 ke E6
R23. Realization dari E24 ke E7
R24. Realization dari E24 ke E8
R25. Realization dari E24 ke E9
R26. Serving dari E25 ke E38
R27. Serving dari E25 ke E39
R28. Serving dari E26 ke E40
R29. Realization dari E17 ke E11
R30. Realization dari E17 ke E10
R31. Serving dari E17 ke E41
R32. Realization dari E13 ke E12
R33. Assignment dari E44 ke E38
R34. Assignment dari E44 ke E35
R35. Aggregation dari E44 ke E46
R36. Aggregation dari E44 ke E45
R37. Assignment dari E48 ke E39
R38. Assignment dari E49 ke E39
R39. Assignment dari E47 ke E41
R40. Assignment dari E47 ke E40
R41. Assignment dari E47 ke E43
R42. Assignment dari E47 ke E42
