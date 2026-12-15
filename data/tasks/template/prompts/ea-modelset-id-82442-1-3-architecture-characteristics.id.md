Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 15 hubungan.
Judul: 1.3. Architecture Characteristics

Elemen:
E1. Container "Usability Characteristics"
E2. Container "Security Characteristics"
E3. Requirement "AC.USA.01. Web App Usability" (di dalam E1)
E4. Requirement "AC.USA.02. Mobile App Usability" (di dalam E1)
E5. Requirement "AC.SEC.01. Secure information" (di dalam E2)
E6. Requirement "AC.SEC.02. End User AAA" (di dalam E2)
E7. Requirement "AC.USA.03. [Assumption] Omnichannel experience" (di dalam E1)
E8. Requirement "AC.SEC.03. Device linking" (di dalam E2)
E9. Requirement "AC.SEC.04. Community members find the officers that are willing to connect, officers cannot find the community members" (di dalam E2)
E10. Container "Stability Characteristics"
E11. Container "Confidence Characteristics"
E12. Requirement "AC.STA.01. [Assumption] Uptime 99.95% from monday to friday 9AM to 10PM" (di dalam E10)
E13. Requirement "AC.STA.02. [Assumption] Uptime 99,95% from saturday to sunday from 7AM to 11:59PM" (di dalam E10)
E14. Requirement "AC.CON.01. Users can only have one connection per officer per 24 hours period." (di dalam E11)
E15. Requirement "AC.CON.02. A connection can only happen if the community member and the police officer are within a 10 ft distance from each other" (di dalam E11)
E16. Container "Scalability Characteristics"
E17. Requirement "AC.CON.03. [HARD] Officers location must automatically shut off after 15 minutes" (di dalam E11)
E18. Requirement "AC.SCA.01. [Assumption] Start with little use rate (Friends and Family) and scalate the solution as usage rate increase" (di dalam E16)
E19. Container "Performance Characteristics"
E20. Container "Modifiability Characteristics"
E21. Requirement "AC.PER.01. [Assumption] Connection between police officer and civilians should be stablished in less than 5 seconds from the civilian intention" (di dalam E19)
E22. Requirement "AC.PER.02. [Assumption] Changes in the civilian and police officer score should happen in less than 2 minutes before action (connection, redeption or donation)" (di dalam E19)
E23. Requirement "AC.MOD.01. [Assumption] Integrate with another social media in less than two agile iterations" (di dalam E20)

Hubungan:
R1. Influence dari E5 ke E9
R2. Influence dari E5 ke E8
R3. Influence dari E5 ke E6
R4. Influence dari E5 ke E17
R5. Influence dari E5 ke E14
R6. Association dari E3 ke E4
R7. Association dari E3 ke E7
R8. Association dari E4 ke E7
R9. Association dari E15 ke E14
R10. Association dari E15 ke E17
R11. Influence dari E12 ke E18
R12. Association dari E12 ke E13
R13. Influence dari E13 ke E18
R14. Influence dari E21 ke E18
R15. Influence dari E22 ke E18
