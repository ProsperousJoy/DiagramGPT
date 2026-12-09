Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 35 elemen dan 45 hubungan.
Judul: Revenue Management & Pricing Activity Diagram

Elemen:
E1. Artifact "Capability (Incl. Other Airlines)"
E2. Artifact "Passenger Variable Costs"
E3. Artifact "Ticket Not Under Fare Conditions"
E4. Artifact "Passage Strategy"
E5. Artifact "Fleet Plan"
E6. Artifact "Market Information"
E7. Artifact "Bid History"
E8. Artifact "Passage Budget Target"
E9. Artifact "Taxes and Charges"
E10. Artifact "Bid Prices"
E11. Artifact "Past Reservations"
E12. Artifact "Payment Using Stolen Credit Card"
E13. Artifact "Flight Schedule and Connections"
E14. BusinessProcess "Revenue Management & Pricing Process"
E15. BusinessProcess "Secure Revenue Integrity" (di dalam E14)
E16. BusinessProcess "Define Strategy, Objectives & Methods" (di dalam E14)
E17. BusinessProcess "Analyze Market & Define Tactics" (di dalam E14)
E18. BusinessProcess "Create Proposal" (di dalam E14)
E19. BusinessProcess "Govern Proposal" (di dalam E14)
E20. BusinessProcess "Govern Capacity" (di dalam E14)
E21. Artifact "RM Goals/Budget"
E22. Artifact "Forecast for Price Elasticity"
E23. Artifact "Saleable Capacity"
E24. Artifact "Documentation of Attempted Fraud"
E25. Artifact "Partner Availability"
E26. Artifact "Codeshare Agreements/Special Prorate Agreements"
E27. Artifact "Assessment of Competition"
E28. Artifact "O&D Control Rules"
E29. Artifact "Contingents"
E30. Artifact "Assessment of Market Potential"
E31. Artifact "Product Portfolio and Price Points"
E32. Artifact "Market Goals and Tactics"
E33. Artifact "Price Rules for Bundles"
E34. Artifact "Market Event List"
E35. Artifact "Deployed Fares"

Hubungan:
R1. Triggering dari E16 ke E17
R2. Access dengan accessType=Write dari E16 ke E21
R3. Access dengan accessType=Read dari E16 ke E8
R4. Access dengan accessType=Read dari E16 ke E4
R5. Access dengan accessType=Read dari E16 ke E5
R6. Access dengan accessType=Write dari E16 ke E26
R7. Triggering dari E17 ke E18
R8. Access dengan accessType=Read dari E17 ke E21
R9. Access dengan accessType=Read dari E17 ke E7
R10. Access dengan accessType=Read dari E17 ke E13
R11. Access dengan accessType=Read dari E17 ke E6
R12. Access dengan accessType=Write dari E17 ke E22
R13. Access dengan accessType=Write dari E17 ke E27
R14. Access dengan accessType=Write dari E17 ke E30
R15. Access dengan accessType=Write dari E17 ke E32
R16. Access dengan accessType=Write dari E17 ke E34
R17. Triggering dari E18 ke E19
R18. Access dengan accessType=Read dari E18 ke E9
R19. Access dengan accessType=Read dari E18 ke E22
R20. Access dengan accessType=Read dari E18 ke E27
R21. Access dengan accessType=Read dari E18 ke E30
R22. Access dengan accessType=Read dari E18 ke E32
R23. Access dengan accessType=Read dari E18 ke E34
R24. Access dengan accessType=Write dari E18 ke E31
R25. Access dengan accessType=Write dari E18 ke E33
R26. Access dengan accessType=Write dari E18 ke E35
R27. Triggering dari E19 ke E20
R28. Access dengan accessType=Read dari E19 ke E22
R29. Access dengan accessType=Read dari E19 ke E27
R30. Access dengan accessType=Read dari E19 ke E30
R31. Access dengan accessType=Read dari E19 ke E32
R32. Access dengan accessType=Read dari E19 ke E34
R33. Access dengan accessType=Read dari E19 ke E10
R34. Access dengan accessType=Write dari E19 ke E28
R35. Access dengan accessType=Write dari E19 ke E25
R36. Access dengan accessType=Write dari E15 ke E24
R37. Access dengan accessType=Read dari E15 ke E3
R38. Access dengan accessType=Read dari E15 ke E12
R39. Triggering dari E20 ke E15
R40. Access dengan accessType=Write dari E20 ke E10
R41. Access dengan accessType=Read dari E20 ke E1
R42. Access dengan accessType=Read dari E20 ke E11
R43. Access dengan accessType=Read dari E20 ke E2
R44. Access dengan accessType=Write dari E20 ke E23
R45. Access dengan accessType=Write dari E20 ke E29
