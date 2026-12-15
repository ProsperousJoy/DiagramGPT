Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 31 relationships.
Title: Deployment topology #3

Elements:
E1. BusinessActor "Member State"
E2. BusinessActor "TOOP Network Management"
E3. BusinessActor "Member State"
E4. BusinessActor "Competent Authority"
E5. ApplicationComponent "eIDAS Node" (inside E1)
E6. ApplicationComponent "eIDAS Node" (inside E3)
E7. Node "DC's MS eIDAS Node Server" (inside E1)
E8. Node "DP's MS eIDAS Node Server" (inside E3)
E9. TechnologyCollaboration "eIDAS Node Service Implementation" (inside E7)
E10. TechnologyCollaboration "eIDAS Node Service Implementation" (inside E8)
E11. ApplicationComponent "Semantic Service" (inside E2)
E12. Node "Semantic Server" (inside E2)
E13. BusinessActor "National OOP Layer Provider"
E14. ApplicationComponent "Data Provider System" (inside E4)
E15. SystemSoftware "Semantic Service Implementation" (inside E12)
E16. ApplicationComponent "TOOP Connector" (inside E13)
E17. BusinessActor "Competent Authority"
E18. ApplicationComponent "Data Consumer System" (inside E17)
E19. ApplicationComponent "TOOP Directory"
E20. Node "National OOP Layer System" (inside E13)
E21. ApplicationComponent "TOOP Connector" (inside E18)
E22. Node "Data Provider System" (inside E4)
E23. Node "TOOP Directory Server"
E24. TechnologyCollaboration "TOOP Directory Service Implementation" (inside E23)
E25. Node "Data Consumer System" (inside E17)
E26. ApplicationComponent "SMP (DC)" (inside E17)
E27. ApplicationComponent "SMP (DP)" (inside E13)
E28. Node "SMP Server (DC)" (inside E17)
E29. Node "BDXL Server" (inside E2)
E30. SystemSoftware "SMP Service Implementation" (inside E28)
E31. Node "SMP Server (DP)" (inside E13)
E32. TechnologyCollaboration "BDXL Back-end interface" (inside E29)
E33. SystemSoftware "SMP Service Implementation" (inside E31)
E34. TechnologyCollaboration "BDXL Implementation" (inside E2)
E35. ApplicationComponent "BDXL" (inside E2)
E36. ApplicationComponent "AS Access Point (DC)" (inside E17)
E37. ApplicationComponent "AS Access Point (DP)" (inside E13)
E38. Node "DNS Server" (inside E2)
E39. Node "Access Point (DP)" (inside E13)
E40. Node "Access Point (DC)" (inside E17)
E41. SystemSoftware "AS4 Message Service Handler" (inside E39)
E42. SystemSoftware "AS4 Message Service Handler" (inside E40)

Relationships:
R1. Serving from E7 to E25
R2. Realization from E9 to E5
R3. Realization from E25 to E18
R4. Realization from E28 to E26
R5. Serving from E28 to E25
R6. Realization from E40 to E36
R7. Serving from E40 to E25
R8. Serving from E40 to E39
R9. Realization from E22 to E14
R10. Serving from E8 to E7
R11. Realization from E10 to E6
R12. Realization from E12 to E11
R13. Serving from E12 to E25
R14. Serving from E12 to E20
R15. Serving from E38 to E25
R16. Flow from E29 to E38
R17. Serving from E29 to E31
R18. Serving from E29 to E28
R19. Realization from E34 to E35
R20. Composition from E34 to E29
R21. Composition from E34 to E38
R22. Realization from E23 to E19
R23. Serving from E23 to E25
R24. Realization from E20 to E16
R25. Serving from E20 to E22
R26. Realization from E31 to E27
R27. Serving from E31 to E23
R28. Serving from E31 to E20
R29. Realization from E39 to E37
R30. Serving from E39 to E40
R31. Serving from E39 to E20
