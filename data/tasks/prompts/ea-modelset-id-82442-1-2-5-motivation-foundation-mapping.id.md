Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 38 elemen dan 29 hubungan.
Judul: 1.2.5. Motivation - Foundation mapping

Elemen:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM"
E3. Requirement "AC.USA.02. Mobile App Usability"
E4. Requirement "UC15. As heyblue admin I want to track how the points were used for each user"
E5. Requirement "UC01. As hey blue administrator I want to get reports and analytics of the application activity"
E6. Requirement "UC02. As hey blue administrator I want to share aggregated tracking data with local media outlets, automatically"
E7. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM"
E8. Requirement "AC.SEC.02. End User AAA"
E9. Requirement "UC07. [OPTION] As a user I want to connect to my social media profile"
E10. Requirement "AC.SEC.01. Secure information"
E11. Requirement "UC05. [HARD] As a user I want to share information about my profile in social media"
E12. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase"
E13. Requirement "AC.USA.01. Web App Usability"
E14. Requirement "UC18. As heyBlue Admin I want to know the users zip codes to share revenues with community in the user area"
E15. Requirement "UC17. As a community member I want to see how many connections each participating officer has made"
E16. Requirement "UC03. As a local media outlet I want to subscribe to get access to aggregated data"
E17. Requirement "UC08. [HARD] As a user i want to opt-in and out of push notifications"
E18. Requirement "AC.SEC.05 [Assumption] User profile should be validated for each user (civilian, police officer, family in needs, business, charity)"
E19. Requirement "AC.SEC.03. Device linking"
E20. Requirement "UC11. As a business/charity I want to create a storefront to encourage users to redeem or donate their points"
E21. Requirement "UC06. [HARD] As HeyBlue Admin I want the app to track the location of the users"
E22. Container "Reference model domain & business functions"
E23. BusinessFunction "5. Foundation"
E24. BusinessFunction "5.1. APIs" (di dalam E23)
E25. BusinessFunction "5.2. Widgets" (di dalam E23)
E26. BusinessFunction "5.3. Analytics" (di dalam E23)
E27. BusinessFunction "5.4. Notifications" (di dalam E23)
E28. BusinessFunction "5.5. Authentication & Authorization" (di dalam E23)
E29. BusinessFunction "5.6. Content" (di dalam E23)
E30. BusinessFunction "5.7. Privacy and Security" (di dalam E23)
E31. Container "Constraints"
E32. Constraint "CONS.01. The cost should be as little as possible"
E33. Constraint "CONS.05. [Assumption] There is no restriction about technology"
E34. Constraint "CONS.07. Compliance with GDPR"
E35. Constraint "CONS.02. Application should be mobile and web"
E36. Constraint "CONS.06. [Assumption] Define a solution that evolve with a team"
E37. Constraint "CONS.08. Solution should be launched on september 11, 2023"
E38. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Hubungan:
R1. Realization dari E23 ke E32
R2. Realization dari E23 ke E35
R3. Realization dari E23 ke E33
R4. Realization dari E23 ke E36
R5. Realization dari E23 ke E34
R6. Realization dari E23 ke E37
R7. Realization dari E23 ke E12
R8. Realization dari E23 ke E2
R9. Realization dari E23 ke E7
R10. Realization dari E23 ke E13
R11. Realization dari E23 ke E3
R12. Realization dari E26 ke E5
R13. Realization dari E26 ke E6
R14. Realization dari E26 ke E16
R15. Realization dari E26 ke E4
R16. Realization dari E26 ke E15
R17. Realization dari E26 ke E14
R18. Realization dari E27 ke E6
R19. Realization dari E27 ke E17
R20. Realization dari E28 ke E9
R21. Realization dari E28 ke E10
R22. Realization dari E28 ke E8
R23. Realization dari E28 ke E19
R24. Realization dari E28 ke E18
R25. Realization dari E29 ke E20
R26. Realization dari E30 ke E11
R27. Realization dari E30 ke E21
R28. Realization dari E30 ke E10
R29. Association dari E13 ke E3
