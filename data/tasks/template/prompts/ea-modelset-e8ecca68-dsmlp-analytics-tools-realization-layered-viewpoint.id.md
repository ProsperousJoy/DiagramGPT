Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 34 elemen dan 35 hubungan.
Judul: DSMLP Analytics Tools Realization (Layered Viewpoint)

Elemen:
E1. BusinessRole "Platform Operators (business role)"
E2. BusinessRole "Platform Stewards(business role)"
E3. BusinessRole "Data Stewards (business role)"
E4. BusinessRole "Business Use-Case Stewards (business role)"
E5. BusinessRole "Business Use-Case Contributors (business role)"
E6. AndJunction "Junction"
E7. BusinessInterface "Self Service (business interface)"
E8. BusinessInterface "Dashboard (business interface)"
E9. BusinessInterface "Web API (business interface)"
E10. BusinessService "Visualization (business service)"
E11. BusinessService "Discovery (business service)"
E12. Product "Scheduled Report (product)"
E13. Product "Alert (product)"
E14. Product "Real Time Reporting (product)"
E15. BusinessFunction "Consumption (business function)"
E16. BusinessRole "Decision Model Management (business role)"
E17. Product "Scorecard (product)"
E18. BusinessObject "Datasets (business object)"
E19. BusinessService "Advanced Analytics (business service)"
E20. ApplicationCollaboration "Simple, Ad Hoc Discovery and Analysis (application collaboration)"
E21. ApplicationCollaboration "Real Time Interfaces (application collaboration)"
E22. ApplicationCollaboration "Publishing Feeds (application collaboration)"
E23. ApplicationCollaboration "Reporting (application collaboration)"
E24. ApplicationCollaboration "Analytic Tools (application collaboration)"
E25. ApplicationFunction "Raw data interaction (application function)"
E26. ApplicationCollaboration "Analytical Insight Applications (application collaboration)"
E27. ApplicationCollaboration "Real-time Analytics (application collaboration)"
E28. ApplicationFunction "View Based Interaction (application function)"
E29. ApplicationCollaboration "Streaming Analytics (application collaboration)"
E30. ApplicationCollaboration "Event Correlation (application collaboration)"
E31. TechnologyCollaboration "Object Cache (technology collaboration)"
E32. TechnologyCollaboration "Information Access and Feedback (technology collaboration)"
E33. TechnologyCollaboration "VBI SandBoxes (technology collaboration)"
E34. TechnologyCollaboration "Advanced Analytics Sandboxes (technology collaboration)"

Hubungan:
R1. Access dengan accessType=Write dari E15 ke E18
R2. Realization dari E15 ke E11
R3. Realization dari E15 ke E10
R4. Assignment dari E16 ke E15
R5. Assignment dari E16 ke E19
R6. Realization dari E34 ke E25
R7. Realization dari E24 ke E19
R8. Realization dari E25 ke E19
R9. Realization dari E26 ke E19
R10. Realization dari E28 ke E15
R11. Realization dari E33 ke E28
R12. Realization dari E32 ke E28
R13. Realization dari E31 ke E28
R14. Realization dari E27 ke E15
R15. Aggregation dari E27 ke E30
R16. Aggregation dari E27 ke E29
R17. Realization dari E22 ke E15
R18. Realization dari E21 ke E15
R19. Realization dari E20 ke E15
R20. Realization dari E23 ke E15
R21. Serving dari E9 ke E6
R22. Serving dari E9 ke E15
R23. Serving dari E7 ke E6
R24. Serving dari E7 ke E15
R25. Realization dari E13 ke E15
R26. Realization dari E17 ke E15
R27. Realization dari E14 ke E15
R28. Realization dari E12 ke E15
R29. Serving dari E8 ke E6
R30. Serving dari E8 ke E15
R31. Serving dari E6 ke E2
R32. Serving dari E6 ke E1
R33. Serving dari E6 ke E3
R34. Serving dari E6 ke E5
R35. Serving dari E6 ke E4
