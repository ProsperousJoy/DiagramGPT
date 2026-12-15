Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 47 relationships.
Title: ex2b

Elements:
E1. BusinessActor "Customer"
E2. BusinessActor "ArchiSurance"
E3. BusinessInterface "Telephone"
E4. BusinessInterface "E-mail"
E5. BusinessInterface "Web Portal"
E6. BusinessActor "Shared Service Center"
E7. BusinessActor "Back Office"
E8. BusinessActor "Front Office"
E9. Location "Legally Yours (C)"
E10. BusinessFunction "Document Processing"
E11. BusinessFunction "Claims"
E12. BusinessFunction "Underwriting"
E13. BusinessFunction "Customer Relations"
E14. BusinessFunction "Actuarial"
E15. BusinessFunction "Finance"
E16. ApplicationComponent "Document Management System"
E17. ApplicationComponent "Call Center Appication"
E18. ApplicationComponent "VERSA-CLAIM"
E19. ApplicationComponent "General CRM System"
E20. ApplicationComponent "AUTO-U"
E21. ApplicationComponent "P-ADMIN"
E22. ApplicationComponent "AchiSurance Back Office Suite"
E23. Device "Document Management Server"
E24. Device "Front Office General-Purpose Server"
E25. Device "ArchiSurance General-Purpose Server Clusters"
E26. Device "ArchiSurance General-Purpose Back-up Server Clusters"
E27. Device "Document Management Back-up Server"
E28. Location "Home & Away Data Center"
E29. Location "PRO-FIT (A)"
E30. Location "PRO-FIT Data Center"
E31. Location "Home & Away (B)"

Relationships:
R1. Composition from E2 to E6
R2. Composition from E2 to E7
R3. Composition from E2 to E8
R4. Assignment from E7 to E11
R5. Assignment from E7 to E14
R6. Assignment from E7 to E12
R7. Assignment from E7 to E15
R8. Flow from E7 to E10 "5"
R9. Assignment from E8 to E13
R10. Assignment from E8 to E4
R11. Assignment from E8 to E5
R12. Assignment from E8 to E3
R13. Assignment from E6 to E10
R14. Serving from E4 to E1
R15. Serving from E5 to E1
R16. Serving from E3 to E1
R17. Composition from E31 to E28
R18. Assignment from E31 to E7
R19. Assignment from E9 to E8
R20. Composition from E29 to E30
R21. Assignment from E29 to E6
R22. Assignment from E28 to E25
R23. Assignment from E28 to E27
R24. Assignment from E28 to E24
R25. Assignment from E30 to E23
R26. Assignment from E30 to E26
R27. Flow from E11 to E14 "2"
R28. Flow from E11 to E15 "4"
R29. Serving from E18 to E11
R30. Flow from E14 to E12 "1a"
R31. Flow from E14 to E15 "1b"
R32. Serving from E20 to E12
R33. Serving from E20 to E14
R34. Serving from E21 to E12
R35. Serving from E21 to E15
R36. Flow from E10 to E7 "5"
R37. Serving from E16 to E10
R38. Serving from E17 to E13
R39. Realization from E25 to E22
R40. Realization from E27 to E16
R41. Realization from E23 to E16
R42. Realization from E24 to E17
R43. Realization from E24 to E19
R44. Realization from E26 to E22
R45. Composition from E22 to E21
R46. Composition from E22 to E20
R47. Composition from E22 to E18
