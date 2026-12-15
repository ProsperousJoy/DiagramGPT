Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 40 elements and 32 relationships.
Title: Deployment topology #1

Elements:
E1. BusinessActor "Competent Authority"
E2. BusinessActor "Member State"
E3. BusinessActor "TOOP Network Management"
E4. BusinessActor "Member State"
E5. BusinessActor "Competent Authority"
E6. ApplicationComponent "eIDAS Node"
E7. ApplicationComponent "eIDAS Node" (inside E4)
E8. Node "DC's MS eIDAS Node Server" (inside E2)
E9. Node "DP's MS eIDAS Node Server" (inside E4)
E10. TechnologyCollaboration "eIDAS Node Service Implementation" (inside E8)
E11. TechnologyCollaboration "eIDAS Node Service Implementation" (inside E9)
E12. ApplicationComponent "Semantic Service" (inside E3)
E13. Node "Semantic Server" (inside E3)
E14. ApplicationComponent "Data Consumer System" (inside E1)
E15. ApplicationComponent "Data Provider System" (inside E5)
E16. ApplicationComponent "TOOP Connector" (inside E14)
E17. SystemSoftware "Semantic Service Implementation" (inside E13)
E18. ApplicationComponent "TOOP Connector" (inside E15)
E19. ApplicationComponent "TOOP Directory"
E20. Node "Data Consumer System" (inside E1)
E21. Node "Data Provider System" (inside E5)
E22. Node "TOOP Directory Server"
E23. TechnologyCollaboration "TOOP Directory Service Implementation" (inside E22)
E24. ApplicationComponent "SMP (DC)" (inside E2)
E25. ApplicationComponent "SMP (DP)" (inside E4)
E26. Node "SMP Server (DP)" (inside E4)
E27. Node "SMP Server (DC)" (inside E2)
E28. Node "BDXL Server" (inside E3)
E29. SystemSoftware "SMP Service Implementation" (inside E26)
E30. SystemSoftware "SMP Service Implementation" (inside E27)
E31. TechnologyCollaboration "BDXL Back-end interface" (inside E28)
E32. TechnologyCollaboration "BDXL Implementation" (inside E3)
E33. ApplicationComponent "BDXL" (inside E3)
E34. ApplicationComponent "AS Access Point (DP)" (inside E4)
E35. ApplicationComponent "AS Access Point (DC)" (inside E2)
E36. Node "DNS Server" (inside E3)
E37. Node "Access Point (DP)" (inside E4)
E38. Node "Access Point (DC)" (inside E2)
E39. SystemSoftware "AS4 Message Service Handler" (inside E37)
E40. SystemSoftware "AS4 Message Service Handler" (inside E38)

Relationships:
R1. Realization from E21 to E15
R2. Serving from E9 to E8
R3. Realization from E11 to E7
R4. Serving from E26 to E21
R5. Realization from E26 to E25
R6. Serving from E26 to E20
R7. Serving from E26 to E22
R8. Serving from E37 to E21
R9. Realization from E37 to E34
R10. Serving from E37 to E38
R11. Realization from E13 to E12
R12. Serving from E13 to E21
R13. Serving from E13 to E20
R14. Serving from E36 to E20
R15. Serving from E36 to E21
R16. Serving from E28 to E27
R17. Serving from E28 to E26
R18. Flow from E28 to E36
R19. Composition from E32 to E28
R20. Composition from E32 to E36
R21. Realization from E32 to E33
R22. Realization from E38 to E35
R23. Serving from E38 to E37
R24. Serving from E38 to E20
R25. Realization from E27 to E24
R26. Serving from E27 to E20
R27. Serving from E27 to E21
R28. Serving from E8 to E20
R29. Realization from E10 to E6
R30. Realization from E20 to E14
R31. Realization from E22 to E19
R32. Serving from E22 to E20
