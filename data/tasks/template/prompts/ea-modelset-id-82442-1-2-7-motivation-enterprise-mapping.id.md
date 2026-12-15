Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 21 hubungan.
Judul: 1.2.7. Motivation - Enterprise mapping

Elemen:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM"
E3. Requirement "UC21 [Assumption][OPTION] As an investor I want to get information about the financial and accounting statements of the company"
E4. Requirement "UC22 [Assumption][OPTION] as HeyBlue Admin I want to control the financial performance"
E5. Requirement "UC05. [HARD] As a user I want to share information about my profile in social media"
E6. Requirement "UC23[Assumption][OPTION] As IT responsible of HeyBlue I want best practices, tools to ensure an efficient IT Value delivery"
E7. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM"
E8. Requirement "UC20 [Assumption][OPTION] As a HeyBlue Admin I want to ensure the employee experience, including recruiting, upskilling and lifecycle"
E9. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase"
E10. Requirement "UC07. [OPTION] As a user I want to connect to my social media profile"
E11. Requirement "AC.MOD.01. [Assumption] Integrate with another social media in less than two agile iterations"
E12. Requirement "UC24[Assumption][OPTION] As HeyBlue Admin I want to control and manage the risks, mainly the fraud related risks"
E13. Container "Reference model domain & business functions"
E14. BusinessFunction "7. Enterprise"
E15. BusinessFunction "7.1. Investments" (di dalam E14)
E16. BusinessFunction "7.2. Human Resources" (di dalam E14)
E17. BusinessFunction "7.3. Regulatory Compliance" (di dalam E14)
E18. BusinessFunction "7.4. Information Management" (di dalam E14)
E19. BusinessFunction "7.5. Finance & Treasury" (di dalam E14)
E20. BusinessFunction "7.6. Integration Management" (di dalam E14)
E21. BusinessFunction "7.7. Enterprise Wide IT" (di dalam E14)
E22. BusinessFunction "7.8. Risk & Fraud Management" (di dalam E14)
E23. Container "Constraints"
E24. Constraint "CONS.01. The cost should be as little as possible"
E25. Constraint "CONS.06. [Assumption] Define a solution that evolve with a team"
E26. Constraint "CONS.08. Solution should be launched on september 11, 2023"
E27. Constraint "CONS.05. [Assumption] There is no restriction about technology"
E28. Constraint "CONS.07. Compliance with GDPR"
E29. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Hubungan:
R1. Realization dari E14 ke E9
R2. Realization dari E14 ke E2
R3. Realization dari E14 ke E7
R4. Realization dari E14 ke E24
R5. Realization dari E14 ke E27
R6. Realization dari E14 ke E25
R7. Realization dari E14 ke E28
R8. Realization dari E14 ke E26
R9. Realization dari E15 ke E3
R10. Realization dari E16 ke E8
R11. Realization dari E17 ke E28
R12. Realization dari E18 ke E6
R13. Realization dari E19 ke E3
R14. Realization dari E19 ke E4
R15. Realization dari E20 ke E11
R16. Realization dari E20 ke E5
R17. Realization dari E20 ke E10
R18. Realization dari E21 ke E11
R19. Realization dari E21 ke E6
R20. Realization dari E22 ke E12
R21. Association dari E2 ke E7
