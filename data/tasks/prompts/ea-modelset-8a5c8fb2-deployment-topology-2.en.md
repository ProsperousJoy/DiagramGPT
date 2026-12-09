Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 40 elements and 30 relationships.
Title: Deployment topology #2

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
E13. ApplicationComponent "Data Provider System" (inside E4)
E14. SystemSoftware "Semantic Service Implementation" (inside E12)
E15. ApplicationComponent "TOOP Connector" (inside E13)
E16. BusinessActor "Competent Authority"
E17. ApplicationComponent "Data Consumer System" (inside E16)
E18. ApplicationComponent "TOOP Directory"
E19. ApplicationComponent "TOOP Connector" (inside E17)
E20. Node "Data Provider System" (inside E4)
E21. Node "TOOP Directory Server"
E22. TechnologyCollaboration "TOOP Directory Service Implementation" (inside E21)
E23. Node "Data Consumer System" (inside E16)
E24. ApplicationComponent "SMP (DC)" (inside E16)
E25. ApplicationComponent "SMP (DP)" (inside E3)
E26. Node "SMP Server (DP)" (inside E3)
E27. Node "SMP Server (DC)" (inside E16)
E28. Node "BDXL Server" (inside E2)
E29. SystemSoftware "SMP Service Implementation" (inside E26)
E30. SystemSoftware "SMP Service Implementation" (inside E27)
E31. TechnologyCollaboration "BDXL Back-end interface" (inside E28)
E32. TechnologyCollaboration "BDXL Implementation" (inside E2)
E33. ApplicationComponent "BDXL" (inside E2)
E34. ApplicationComponent "AS Access Point (DC)" (inside E16)
E35. ApplicationComponent "AS Access Point (DP)" (inside E3)
E36. Node "DNS Server" (inside E2)
E37. Node "Access Point (DP)" (inside E3)
E38. Node "Access Point (DC)" (inside E16)
E39. SystemSoftware "AS4 Message Service Handler" (inside E37)
E40. SystemSoftware "AS4 Message Service Handler" (inside E38)

Relationships:
R1. Serving from E7 to E23
R2. Realization from E9 to E5
R3. Realization from E23 to E17
R4. Realization from E27 to E24
R5. Serving from E27 to E23
R6. Realization from E38 to E34
R7. Serving from E38 to E23
R8. Serving from E38 to E37
R9. Realization from E20 to E13
R10. Serving from E8 to E7
R11. Realization from E10 to E6
R12. Serving from E26 to E20
R13. Realization from E26 to E25
R14. Serving from E26 to E21
R15. Realization from E37 to E35
R16. Serving from E37 to E20
R17. Serving from E37 to E38
R18. Realization from E12 to E11
R19. Serving from E12 to E20
R20. Serving from E12 to E23
R21. Serving from E36 to E20
R22. Serving from E36 to E23
R23. Flow from E28 to E36
R24. Serving from E28 to E26
R25. Serving from E28 to E27
R26. Realization from E32 to E33
R27. Composition from E32 to E28
R28. Composition from E32 to E36
R29. Realization from E21 to E18
R30. Serving from E21 to E23
