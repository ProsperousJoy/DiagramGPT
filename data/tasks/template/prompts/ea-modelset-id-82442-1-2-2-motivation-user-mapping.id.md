Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 36 elemen dan 33 hubungan.
Judul: 1.2.2. Motivation - User mapping

Elemen:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "UC04. [HARD] As a User I want to connect to another users"
E3. Requirement "AC.MOD.01. [Assumption] Integrate with another social media in less than two agile iterations"
E4. Requirement "UC05. [HARD] As a user I want to share information about my profile in social media"
E5. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (di dalam E1)
E6. Requirement "AC.SEC.01. Secure information"
E7. Requirement "AC.SEC.02. End User AAA"
E8. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase"
E9. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM"
E10. Requirement "UC10. As an officer I want to find charities where I can gift the points"
E11. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM"
E12. Requirement "UC08. [HARD] As a user i want to opt-in and out of push notifications"
E13. Requirement "AC.USA.02. Mobile App Usability"
E14. Requirement "AC.SEC.03. Device linking"
E15. Requirement "UC06. [HARD] As HeyBlue Admin I want the app to track the location of the users"
E16. Requirement "UC18. As heyBlue Admin I want to know the users zip codes to share revenues with community in the user area"
E17. Requirement "UC09. As a civilian I want to find retail stablishments to redeem my points"
E18. Requirement "UC17. As a community member I want to see how many connections each participating officer has made"
E19. Requirement "UC07. [OPTION] As a user I want to connect to my social media profile"
E20. Requirement "AC.USA.01. Web App Usability"
E21. Container "Reference model domain & business functions"
E22. BusinessFunction "2. User"
E23. BusinessFunction "2.1. Identity" (di dalam E22)
E24. BusinessFunction "2.2. Addressing" (di dalam E22)
E25. BusinessFunction "2.3. Social Graph" (di dalam E22)
E26. BusinessFunction "2.4. Profile" (di dalam E22)
E27. Container "Constraints"
E28. Constraint "CONS.01. The cost should be as little as possible" (di dalam E27)
E29. Constraint "CONS.05. [Assumption] There is no restriction about technology" (di dalam E27)
E30. Constraint "CONS.04. The officer location feature must be implemented in a way that ensure the officer confidence on its privacy, non disclosure and safety" (di dalam E27)
E31. Constraint "CONS.06. [Assumption] Define a solution that evolve with a team" (di dalam E27)
E32. Constraint "CONS.02. Application should be mobile and web" (di dalam E27)
E33. Constraint "CONS.07. Compliance with GDPR" (di dalam E27)
E34. Constraint "CONS.03. The solution should be limited to USA cities (by Zip Codes)" (di dalam E27)
E35. Constraint "CONS.08. Solution should be launched on september 11, 2023" (di dalam E27)
E36. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Hubungan:
R1. Realization dari E22 ke E28
R2. Realization dari E22 ke E32
R3. Realization dari E22 ke E29
R4. Realization dari E22 ke E31
R5. Realization dari E22 ke E33
R6. Realization dari E22 ke E35
R7. Realization dari E22 ke E8
R8. Realization dari E22 ke E11
R9. Realization dari E22 ke E9
R10. Realization dari E22 ke E20
R11. Realization dari E22 ke E13
R12. Realization dari E22 ke E5
R13. Realization dari E23 ke E4
R14. Realization dari E23 ke E2
R15. Realization dari E23 ke E6
R16. Realization dari E23 ke E7
R17. Realization dari E23 ke E14
R18. Realization dari E24 ke E15
R19. Realization dari E24 ke E16
R20. Realization dari E24 ke E34
R21. Realization dari E24 ke E30
R22. Realization dari E24 ke E3
R23. Realization dari E25 ke E2
R24. Realization dari E25 ke E17
R25. Realization dari E25 ke E10
R26. Realization dari E25 ke E18
R27. Realization dari E26 ke E4
R28. Realization dari E26 ke E19
R29. Realization dari E26 ke E12
R30. Realization dari E26 ke E3
R31. Association dari E20 ke E13
R32. Association dari E20 ke E5
R33. Association dari E13 ke E5
