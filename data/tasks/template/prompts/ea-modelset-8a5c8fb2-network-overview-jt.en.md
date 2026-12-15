Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 25 relationships.
Title: Network overview_JT

Elements:
E1. Location "Member State"
E2. CommunicationNetwork "Internet"
E3. Location "Member State"
E4. Node "DC's MS eIDAS Node Server" (inside E1)
E5. CommunicationNetwork "eIDAS network"
E6. Node "DP's MS eIDAS Node Server" (inside E3)
E7. CommunicationNetwork "National Network of DC" (inside E1)
E8. CommunicationNetwork "National Network of DP" (inside E3)
E9. Node "Data Consumer System" (inside E1)
E10. Node "Data Provider System" (inside E3)
E11. Node "SMP Server (DC)" (inside E1)
E12. Node "SMP Server (DP)" (inside E3)
E13. Node "Access Point (DC)" (inside E1)
E14. Node "Access Point (DP)" (inside E3)
E15. Location "Central"
E16. Node "Semantic Server" (inside E15)
E17. Node "Central Trust List Server" (inside E15)
E18. Node "DNS Server"
E19. Node "BDXL Server" (inside E15)
E20. Node "TOOP Directory Server" (inside E15)
E21. Node "DC's MS Trust List Server" (inside E1)
E22. Node "DP's MS Trust List Server" (inside E3)
E23. CommunicationNetwork "LAN" (inside E15)

Relationships:
R1. Association from E23 to E19
R2. Association from E23 to E18
R3. Association from E17 to E2
R4. Association from E12 to E2
R5. Association from E14 to E2
R6. Association from E8 to E12
R7. Association from E8 to E6
R8. Association from E8 to E14
R9. Association from E10 to E8
R10. Association from E10 to E2
R11. Association from E22 to E2
R12. Association from E7 to E9
R13. Association from E7 to E11
R14. Association from E7 to E4
R15. Association from E7 to E13
R16. Association from E13 to E2
R17. Association from E9 to E2
R18. Association from E21 to E2
R19. Association from E2 to E20
R20. Association from E2 to E19
R21. Association from E2 to E16
R22. Association from E2 to E11
R23. Association from E18 to E2
R24. Association from E5 to E6
R25. Association from E5 to E4
