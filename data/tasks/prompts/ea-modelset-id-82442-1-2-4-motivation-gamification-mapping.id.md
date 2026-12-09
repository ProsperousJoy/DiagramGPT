Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 31 hubungan.
Judul: 1.2.4. Motivation - Gamification mapping

Elemen:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (di dalam E1)
E3. Requirement "AC.USA.01. Web App Usability"
E4. Requirement "UC15. As heyblue admin I want to track how the points were used for each user"
E5. Requirement "UC19. As a civilian I want to say hi to a police officer to gain points"
E6. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase"
E7. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM"
E8. Requirement "UC11. As a business/charity I want to create a storefront to encourage users to redeem or donate their points"
E9. Requirement "UC09. As a civilian I want to find retail stablishments to redeem my points"
E10. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM"
E11. Requirement "AC.USA.02. Mobile App Usability"
E12. Requirement "AC.SEC.01. Secure information"
E13. Requirement "UC14. As a user I want to receive positive reinforcement through intrinsec reward system based on my activity"
E14. Requirement "AC.PER.02. [Assumption] Changes in the civilian and police officer score should happen in less than 2 minutes before action (connection, redeption or donation)"
E15. Requirement "UC12. As a Business I want to manage the catalog of products and the point value assigned to them"
E16. Requirement "UC10. As an officer I want to find charities where I can gift the points"
E17. Requirement "UC13. As a municipality I want to allow civilians to redeem the points to pay fines or fees"
E18. Requirement "AC.SEC.02. End User AAA"
E19. Container "Reference model domain & business functions"
E20. BusinessFunction "4. Gamification"
E21. BusinessFunction "4.1. Score" (di dalam E20)
E22. BusinessFunction "4.2. Scoring rules" (di dalam E20)
E23. BusinessFunction "4.3. Redemption Rules" (di dalam E20)
E24. BusinessFunction "4.4. Redemption Prizes" (di dalam E20)
E25. Container "Constraints"
E26. Constraint "CONS.01. The cost should be as little as possible"
E27. Constraint "CONS.05. [Assumption] There is no restriction about technology"
E28. Constraint "CONS.07. Compliance with GDPR"
E29. Constraint "CONS.02. Application should be mobile and web"
E30. Constraint "CONS.06. [Assumption] Define a solution that evolve with a team"
E31. Constraint "CONS.08. Solution should be launched on september 11, 2023"
E32. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Hubungan:
R1. Realization dari E20 ke E6
R2. Realization dari E20 ke E12
R3. Realization dari E20 ke E18
R4. Realization dari E20 ke E7
R5. Realization dari E20 ke E10
R6. Realization dari E20 ke E3
R7. Realization dari E20 ke E11
R8. Realization dari E20 ke E26
R9. Realization dari E20 ke E29
R10. Realization dari E20 ke E27
R11. Realization dari E20 ke E30
R12. Realization dari E20 ke E28
R13. Realization dari E20 ke E31
R14. Realization dari E20 ke E2
R15. Realization dari E21 ke E13
R16. Realization dari E21 ke E4
R17. Realization dari E21 ke E14
R18. Realization dari E22 ke E13
R19. Realization dari E22 ke E5
R20. Realization dari E22 ke E14
R21. Realization dari E23 ke E8
R22. Realization dari E23 ke E15
R23. Realization dari E23 ke E16
R24. Realization dari E23 ke E17
R25. Realization dari E23 ke E14
R26. Realization dari E24 ke E9
R27. Realization dari E24 ke E16
R28. Realization dari E24 ke E8
R29. Realization dari E24 ke E15
R30. Realization dari E24 ke E17
R31. Association dari E3 ke E11
