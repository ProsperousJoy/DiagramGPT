Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 34 elements and 35 relationships.
Title: DSMLP Analytics Tools Realization (Layered Viewpoint)

Elements:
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

Relationships:
R1. Access with accessType=Write from E15 to E18
R2. Realization from E15 to E11
R3. Realization from E15 to E10
R4. Assignment from E16 to E15
R5. Assignment from E16 to E19
R6. Realization from E34 to E25
R7. Realization from E24 to E19
R8. Realization from E25 to E19
R9. Realization from E26 to E19
R10. Realization from E28 to E15
R11. Realization from E33 to E28
R12. Realization from E32 to E28
R13. Realization from E31 to E28
R14. Realization from E27 to E15
R15. Aggregation from E27 to E30
R16. Aggregation from E27 to E29
R17. Realization from E22 to E15
R18. Realization from E21 to E15
R19. Realization from E20 to E15
R20. Realization from E23 to E15
R21. Serving from E9 to E6
R22. Serving from E9 to E15
R23. Serving from E7 to E6
R24. Serving from E7 to E15
R25. Realization from E13 to E15
R26. Realization from E17 to E15
R27. Realization from E14 to E15
R28. Realization from E12 to E15
R29. Serving from E8 to E6
R30. Serving from E8 to E15
R31. Serving from E6 to E2
R32. Serving from E6 to E1
R33. Serving from E6 to E3
R34. Serving from E6 to E5
R35. Serving from E6 to E4
