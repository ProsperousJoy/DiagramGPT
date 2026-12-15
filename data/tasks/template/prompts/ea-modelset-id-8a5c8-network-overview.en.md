Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 25 relationships.
Title: Network overview

Elements:
E1. Location "DC's Member State"
E2. Location "DP's Member State"
E3. Node "DC's MS eIDAS Node Server" (inside E1)
E4. CommunicationNetwork "eIDAS network"
E5. Node "DP's MS eIDAS Node Server" (inside E2)
E6. CommunicationNetwork "National Network of DC" (inside E1)
E7. CommunicationNetwork "National Network of DP" (inside E2)
E8. Node "Data Consumer System" (inside E1)
E9. Node "Data Provider System" (inside E2)
E10. Node "SMP Server (DC)" (inside E1)
E11. Node "SMP Server (DP)" (inside E2)
E12. CommunicationNetwork "Internet"
E13. Node "Access Point (DC)" (inside E1)
E14. Node "Access Point (DP)" (inside E2)
E15. Location "Central"
E16. Node "Semantic Server" (inside E15)
E17. Node "Central Trust List Server" (inside E15)
E18. Node "DNS Server"
E19. Node "BDXL Server" (inside E15)
E20. Node "TOOP Directory Server" (inside E15)
E21. Node "Member State Trust List Server" (inside E1)
E22. Node "Member State Trust List Server (copy)" (inside E2)
E23. CommunicationNetwork "LAN" (inside E15)

Relationships:
R1. Association from E23 to E19
R2. Association from E23 to E18
R3. Association from E17 to E12
R4. Association from E11 to E12
R5. Association from E14 to E12
R6. Association from E7 to E11
R7. Association from E7 to E5
R8. Association from E7 to E14
R9. Association from E9 to E7
R10. Association from E9 to E12
R11. Association from E22 to E12
R12. Association from E6 to E8
R13. Association from E6 to E10
R14. Association from E6 to E3
R15. Association from E6 to E13
R16. Association from E13 to E12
R17. Association from E8 to E12
R18. Association from E21 to E12
R19. Association from E12 to E20
R20. Association from E12 to E19
R21. Association from E12 to E16
R22. Association from E12 to E10
R23. Association from E18 to E12
R24. Association from E4 to E5
R25. Association from E4 to E3
