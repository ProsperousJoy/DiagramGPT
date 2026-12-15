Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 17 relationships.
Title: ex4a

Elements:
E1. Location "PRO-FIT (A)"
E2. CommunicationNetwork "Internal LAN A" (inside E1)
E3. Device "Firewall Cluster A" (inside E1)
E4. Device "Media Server A" (inside E1)
E5. CommunicationNetwork "GlobalNet VPN"
E6. Location "Home & Away (B)"
E7. Device "Firewall Cluster B" (inside E6)
E8. CommunicationNetwork "Internal LAN B" (inside E6)
E9. CommunicationNetwork "Internet"
E10. CommunicationNetwork "PSTN"
E11. Device "Media Server B" (inside E6)
E12. CommunicationNetwork "WideNet VPN"
E13. Location "Legally Yours (C)"
E14. CommunicationNetwork "Internal LAN C" (inside E13)
E15. Device "Firewall Cluster C" (inside E13)
E16. Device "Media Server C" (inside E13)

Relationships:
R1. Association from E5 to E12
R2. Association from E5 to E10
R3. Association from E5 to E9
R4. Association from E12 to E10
R5. Association from E12 to E9
R6. Association from E7 to E5
R7. Association from E7 to E12
R8. Association from E8 to E7
R9. Association from E11 to E8
R10. Association from E15 to E5
R11. Association from E15 to E12
R12. Association from E14 to E15
R13. Association from E16 to E14
R14. Association from E3 to E5
R15. Association from E3 to E12
R16. Association from E2 to E3
R17. Association from E4 to E2
