Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 35 elements and 28 relationships.
Title: Deployment topology #1

Elements:
E1. Location "DC's Member State"
E2. Location "Central"
E3. Location "DP's Member State"
E4. Node "DP's MS eIDAS Node Server" (inside E3)
E5. Node "DC's MS eIDAS Node Server" (inside E1)
E6. ApplicationComponent "eIDAS Node" (inside E3)
E7. ApplicationComponent "eIDAS Node" (inside E1)
E8. TechnologyCollaboration "eIDAS Node Service Implementation" (inside E4)
E9. TechnologyCollaboration "eIDAS Node Service Implementation" (inside E5)
E10. ApplicationComponent "Semantic Mapping Service" (inside E2)
E11. Node "Semantic Server" (inside E2)
E12. ApplicationComponent "Data Consumer System" (inside E1)
E13. ApplicationComponent "Data Provider System" (inside E3)
E14. SystemSoftware "Semantic Service Implementation" (inside E11)
E15. ApplicationComponent "TOOP Connector" (inside E12)
E16. ApplicationComponent "TOOP Directory" (inside E2)
E17. Node "Data Consumer System" (inside E1)
E18. Node "Data Provider System" (inside E3)
E19. Node "TOOP Directory Server" (inside E2)
E20. TechnologyCollaboration "TOOP Directory Service Implementation" (inside E19)
E21. ApplicationComponent "SMP (DP)" (inside E3)
E22. ApplicationComponent "SMP (DC)" (inside E1)
E23. Node "SMP Server (DP)" (inside E3)
E24. Node "SMP Server (DC)" (inside E1)
E25. Node "BDXL Server" (inside E2)
E26. SystemSoftware "SMP Service Implementation" (inside E23)
E27. SystemSoftware "SMP Service Implementation" (inside E24)
E28. TechnologyCollaboration "BDXL Back-end interface" (inside E25)
E29. Node "DNS Server" (inside E2)
E30. ApplicationComponent "AS Access Point (DP)" (inside E3)
E31. ApplicationComponent "AS Access Point (DC)" (inside E1)
E32. Node "Access Point (DP)" (inside E3)
E33. Node "Access Point (DC)" (inside E1)
E34. SystemSoftware "AS4 Message Service Handler" (inside E32)
E35. SystemSoftware "AS4 Message Service Handler" (inside E33)

Relationships:
R1. Serving from E4 to E5
R2. Realization from E8 to E6
R3. Realization from E18 to E13
R4. Serving from E23 to E19
R5. Serving from E23 to E18
R6. Serving from E23 to E17
R7. Realization from E23 to E21
R8. Serving from E32 to E18
R9. Serving from E32 to E33
R10. Realization from E32 to E30
R11. Serving from E29 to E18
R12. Serving from E29 to E17
R13. Flow from E25 to E29
R14. Serving from E25 to E23
R15. Serving from E25 to E24
R16. Serving from E19 to E17
R17. Realization from E19 to E16
R18. Serving from E11 to E18
R19. Serving from E11 to E17
R20. Realization from E11 to E10
R21. Serving from E24 to E17
R22. Realization from E24 to E22
R23. Realization from E17 to E12
R24. Serving from E33 to E32
R25. Serving from E33 to E17
R26. Realization from E33 to E31
R27. Serving from E5 to E17
R28. Realization from E9 to E7
