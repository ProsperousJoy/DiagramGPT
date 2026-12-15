Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 18 hubungan.
Judul: 1.2.3. Motivation - Ubiquity mapping

Elemen:
E1. Container "Requirements (Use cases & Architecture characteristics)"
E2. Requirement "AC.USA.01. Web App Usability"
E3. Requirement "UC06. [HARD] As HeyBlue Admin I want the app to track the location of the users"
E4. Requirement "AC.CON.02. A connection can only happen if the community member and the police officer are within a 10 ft distance from each other"
E5. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (di dalam E1)
E6. Requirement "AC.USA.02. Mobile App Usability"
E7. Requirement "UC04. [HARD] As a User I want to connect to another users"
E8. Requirement "AC.CON.03. [HARD] Officers location must automatically shut off after 15 minutes"
E9. Requirement "AC.SEC.03. Device linking" (di dalam E1)
E10. Container "Reference model domain & business functions"
E11. BusinessFunction "3. Ubiquity" (di dalam E10)
E12. BusinessFunction "3.1. Location" (di dalam E11)
E13. BusinessFunction "3.2. Device" (di dalam E11)
E14. Container "Constraints"
E15. Constraint "CONS.01. The cost should be as little as possible" (di dalam E14)
E16. Constraint "CONS.03. The solution should be limited to USA cities (by Zip Codes)" (di dalam E14)
E17. Constraint "CONS.05. [Assumption] There is no restriction about technology" (di dalam E14)
E18. Constraint "CONS.07. Compliance with GDPR" (di dalam E14)
E19. Constraint "CONS.02. Application should be mobile and web" (di dalam E14)
E20. Constraint "CONS.04. The officer location feature must be implemented in a way that ensure the officer confidence on its privacy, non disclosure and safety" (di dalam E14)
E21. Constraint "CONS.06. [Assumption] Define a solution that evolve with a team" (di dalam E14)
E22. Constraint "CONS.08. Solution should be launched on september 11, 2023" (di dalam E14)
E23. Label "This view represents the constraints and requirements that have influence over a specific reference business function or entire reference business domain"

Hubungan:
R1. Realization dari E11 ke E22
R2. Realization dari E11 ke E15
R3. Realization dari E11 ke E18
R4. Realization dari E11 ke E19
R5. Realization dari E11 ke E17
R6. Realization dari E11 ke E21
R7. Realization dari E11 ke E2
R8. Realization dari E11 ke E6
R9. Realization dari E11 ke E5
R10. Realization dari E12 ke E7
R11. Realization dari E12 ke E3
R12. Realization dari E12 ke E4
R13. Realization dari E12 ke E8
R14. Realization dari E12 ke E20
R15. Realization dari E12 ke E16
R16. Realization dari E13 ke E9
R17. Association dari E4 ke E8
R18. Association dari E2 ke E6
