Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 20 hubungan.
Judul: 1.2.6. Motivation - Commerce mapping

Elemen:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "AC.USA.02. Mobile App Usability" (di dalam E1)
E3. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (di dalam E1)
E4. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase"
E5. Requirement "UC10. As an officer I want to find charities where I can gift the points"
E6. Requirement "UC13. As a municipality I want to allow civilians to redeem the points to pay fines or fees"
E7. Requirement "UC12. As a Business I want to manage the catalog of products and the point value assigned to them"
E8. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM" (di dalam E1)
E9. Requirement "AC.SEC.01. Secure information"
E10. Requirement "UC09. As a civilian I want to find retail stablishments to redeem my points"
E11. Requirement "UC11. As a business/charity I want to create a storefront to encourage users to redeem or donate their points"
E12. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM"
E13. Requirement "AC.USA.01. Web App Usability"
E14. Container "Reference model domain & business functions"
E15. BusinessFunction "6. Commerce"
E16. BusinessFunction "6.1. Marketplace" (di dalam E15)
E17. BusinessFunction "6.2. Product" (di dalam E15)
E18. Container "Constraints"
E19. Constraint "CONS.01. The cost should be as little as possible" (di dalam E18)
E20. Constraint "CONS.05. [Assumption] There is no restriction about technology" (di dalam E18)
E21. Constraint "CONS.07. Compliance with GDPR" (di dalam E18)
E22. Constraint "CONS.02. Application should be mobile and web" (di dalam E18)
E23. Constraint "CONS.06. [Assumption] Define a solution that evolve with a team" (di dalam E18)
E24. Constraint "CONS.08. Solution should be launched on september 11, 2023" (di dalam E18)
E25. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Hubungan:
R1. Realization dari E15 ke E4
R2. Realization dari E15 ke E9
R3. Realization dari E15 ke E8
R4. Realization dari E15 ke E12
R5. Realization dari E15 ke E13
R6. Realization dari E15 ke E2
R7. Realization dari E15 ke E19
R8. Realization dari E15 ke E22
R9. Realization dari E15 ke E20
R10. Realization dari E15 ke E23
R11. Realization dari E15 ke E21
R12. Realization dari E15 ke E24
R13. Realization dari E15 ke E3
R14. Realization dari E16 ke E10
R15. Realization dari E16 ke E5
R16. Realization dari E16 ke E11
R17. Realization dari E16 ke E6
R18. Realization dari E17 ke E7
R19. Realization dari E17 ke E6
R20. Association dari E13 ke E2
