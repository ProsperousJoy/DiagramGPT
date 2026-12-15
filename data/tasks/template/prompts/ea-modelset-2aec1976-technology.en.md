Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 10 relationships.
Title: Technology

Elements:
E1. Device "LB Host"
E2. Device "LB Host"
E3. SystemSoftware "HA-Proxy ACTIVE" (inside E1)
E4. SystemSoftware "Ha-Proxy PASSIVE" (inside E2)
E5. CommunicationNetwork "VLAN"
E6. Device "Web Host A"
E7. Device "Web Host B"
E8. Device "Web Host C"
E9. SystemSoftware "Onix UI" (inside E6)
E10. SystemSoftware "Onix UI" (inside E7)
E11. SystemSoftware "Onix UI" (inside E8)
E12. SystemSoftware "Onix HTTP Service" (inside E6)
E13. SystemSoftware "Onix HTTP Service" (inside E7)
E14. SystemSoftware "Onix HTTP Service" (inside E8)
E15. CommunicationNetwork "VLAN"
E16. Device "DB Host"
E17. Device "DB Host"
E18. SystemSoftware "Onix DB Server (HOT STANDBY)" (inside E16)
E19. SystemSoftware "Onix DB Server (WARM STANDBY)" (inside E17)

Relationships:
R1. Association from E6 to E15
R2. Association from E7 to E15
R3. Association from E8 to E15
R4. Association from E15 to E16
R5. Association from E15 to E17
R6. Association from E1 to E5
R7. Association from E2 to E5
R8. Association from E5 to E7
R9. Association from E5 to E6
R10. Association from E5 to E8
