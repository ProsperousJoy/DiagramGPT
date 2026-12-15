Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 49 elements and 42 relationships.
Title: Office 365

Elements:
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
E18. BusinessProcess "License management" (inside E13)
E19. BusinessProcess "Delivery workplace"
E20. BusinessProcess "Employment" (inside E14)
E21. BusinessProcess "User provisioning" (inside E15)
E22. BusinessFunction "Create account" (inside E16)
E23. BusinessProcess "Capacity management" (inside E13)
E24. BusinessProcess "Access exchange"
E25. BusinessProcess "Distribution Outlook client" (inside E24)
E26. BusinessProcess "User provisioning Exchange" (inside E24)
E27. BusinessProcess "Termination of employment" (inside E14)
E28. BusinessProcess "User deprovisioning" (inside E15)
E29. BusinessFunction "Deactivate account" (inside E16)
E30. BusinessProcess "Distribute chat application"
E31. BusinessProcess "Function change" (inside E14)
E32. BusinessProcess "Authorization management" (inside E15)
E33. BusinessFunction "Assign application rights" (inside E16)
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

Relationships:
R1. Serving from E14 to E34
R2. Realization from E14 to E2
R3. Triggering from E20 to E21
R4. Triggering from E27 to E28
R5. Triggering from E31 to E32
R6. Serving from E15 to E36
R7. Realization from E15 to E3
R8. Serving from E15 to E35
R9. Triggering from E21 to E22
R10. Triggering from E28 to E29
R11. Triggering from E32 to E24
R12. Triggering from E32 to E30
R13. Triggering from E32 to E33
R14. Realization from E16 to E4
R15. Serving from E22 to E37
R16. Serving from E29 to E37
R17. Serving from E33 to E38
R18. Realization from E19 to E5
R19. Serving from E30 to E38
R20. Serving from E30 to E41
R21. Serving from E30 to E39
R22. Realization from E30 to E6
R23. Realization from E24 to E7
R24. Realization from E24 to E8
R25. Realization from E24 to E9
R26. Serving from E25 to E38
R27. Serving from E25 to E39
R28. Serving from E26 to E40
R29. Realization from E17 to E11
R30. Realization from E17 to E10
R31. Serving from E17 to E41
R32. Realization from E13 to E12
R33. Assignment from E44 to E38
R34. Assignment from E44 to E35
R35. Aggregation from E44 to E46
R36. Aggregation from E44 to E45
R37. Assignment from E48 to E39
R38. Assignment from E49 to E39
R39. Assignment from E47 to E41
R40. Assignment from E47 to E40
R41. Assignment from E47 to E43
R42. Assignment from E47 to E42
