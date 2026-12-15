Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 47 hubungan.
Judul: ex2b

Elemen:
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

Hubungan:
R1. Composition dari E2 ke E6
R2. Composition dari E2 ke E7
R3. Composition dari E2 ke E8
R4. Assignment dari E7 ke E11
R5. Assignment dari E7 ke E14
R6. Assignment dari E7 ke E12
R7. Assignment dari E7 ke E15
R8. Flow dari E7 ke E10 "5"
R9. Assignment dari E8 ke E13
R10. Assignment dari E8 ke E4
R11. Assignment dari E8 ke E5
R12. Assignment dari E8 ke E3
R13. Assignment dari E6 ke E10
R14. Serving dari E4 ke E1
R15. Serving dari E5 ke E1
R16. Serving dari E3 ke E1
R17. Composition dari E31 ke E28
R18. Assignment dari E31 ke E7
R19. Assignment dari E9 ke E8
R20. Composition dari E29 ke E30
R21. Assignment dari E29 ke E6
R22. Assignment dari E28 ke E25
R23. Assignment dari E28 ke E27
R24. Assignment dari E28 ke E24
R25. Assignment dari E30 ke E23
R26. Assignment dari E30 ke E26
R27. Flow dari E11 ke E14 "2"
R28. Flow dari E11 ke E15 "4"
R29. Serving dari E18 ke E11
R30. Flow dari E14 ke E12 "1a"
R31. Flow dari E14 ke E15 "1b"
R32. Serving dari E20 ke E12
R33. Serving dari E20 ke E14
R34. Serving dari E21 ke E12
R35. Serving dari E21 ke E15
R36. Flow dari E10 ke E7 "5"
R37. Serving dari E16 ke E10
R38. Serving dari E17 ke E13
R39. Realization dari E25 ke E22
R40. Realization dari E27 ke E16
R41. Realization dari E23 ke E16
R42. Realization dari E24 ke E17
R43. Realization dari E24 ke E19
R44. Realization dari E26 ke E22
R45. Composition dari E22 ke E21
R46. Composition dari E22 ke E20
R47. Composition dari E22 ke E18
