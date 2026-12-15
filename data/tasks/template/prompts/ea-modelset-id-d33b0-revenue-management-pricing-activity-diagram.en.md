Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 35 elements and 45 relationships.
Title: Revenue Management & Pricing Activity Diagram

Elements:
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
E15. BusinessProcess "Secure Revenue Integrity" (inside E14)
E16. BusinessProcess "Define Strategy, Objectives & Methods" (inside E14)
E17. BusinessProcess "Analyze Market & Define Tactics" (inside E14)
E18. BusinessProcess "Create Proposal" (inside E14)
E19. BusinessProcess "Govern Proposal" (inside E14)
E20. BusinessProcess "Govern Capacity" (inside E14)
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

Relationships:
R1. Triggering from E16 to E17
R2. Access with accessType=Write from E16 to E21
R3. Access with accessType=Read from E16 to E8
R4. Access with accessType=Read from E16 to E4
R5. Access with accessType=Read from E16 to E5
R6. Access with accessType=Write from E16 to E26
R7. Triggering from E17 to E18
R8. Access with accessType=Read from E17 to E21
R9. Access with accessType=Read from E17 to E7
R10. Access with accessType=Read from E17 to E13
R11. Access with accessType=Read from E17 to E6
R12. Access with accessType=Write from E17 to E22
R13. Access with accessType=Write from E17 to E27
R14. Access with accessType=Write from E17 to E30
R15. Access with accessType=Write from E17 to E32
R16. Access with accessType=Write from E17 to E34
R17. Triggering from E18 to E19
R18. Access with accessType=Read from E18 to E9
R19. Access with accessType=Read from E18 to E22
R20. Access with accessType=Read from E18 to E27
R21. Access with accessType=Read from E18 to E30
R22. Access with accessType=Read from E18 to E32
R23. Access with accessType=Read from E18 to E34
R24. Access with accessType=Write from E18 to E31
R25. Access with accessType=Write from E18 to E33
R26. Access with accessType=Write from E18 to E35
R27. Triggering from E19 to E20
R28. Access with accessType=Read from E19 to E22
R29. Access with accessType=Read from E19 to E27
R30. Access with accessType=Read from E19 to E30
R31. Access with accessType=Read from E19 to E32
R32. Access with accessType=Read from E19 to E34
R33. Access with accessType=Read from E19 to E10
R34. Access with accessType=Write from E19 to E28
R35. Access with accessType=Write from E19 to E25
R36. Access with accessType=Write from E15 to E24
R37. Access with accessType=Read from E15 to E3
R38. Access with accessType=Read from E15 to E12
R39. Triggering from E20 to E15
R40. Access with accessType=Write from E20 to E10
R41. Access with accessType=Read from E20 to E1
R42. Access with accessType=Read from E20 to E11
R43. Access with accessType=Read from E20 to E2
R44. Access with accessType=Write from E20 to E23
R45. Access with accessType=Write from E20 to E29
