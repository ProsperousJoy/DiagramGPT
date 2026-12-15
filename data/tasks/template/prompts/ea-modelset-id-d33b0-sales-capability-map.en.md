Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 2 relationships.
Title: Sales Capability Map

Elements:
E1. Capability "Sales"
E2. Capability "Sales Agent Channels" (inside E1)
E3. Capability "Inventory Management" (inside E1)
E4. Capability "Reservation Ticketing" (inside E1)
E5. Capability "Report Sales Agent Statistics" (inside E2)
E6. Capability "Manage Seat Inventory" (inside E3)
E7. Capability "Search Flight" (inside E4)
E8. Capability "Manage Direct Sales Agents" (inside E2)
E9. Capability "Manage Wait Lists" (inside E3)
E10. Capability "Search Basic Flight" (inside E4)
E11. Capability "Manage Sales Accounts" (inside E2)
E12. Capability "Distribute Schedule" (inside E3)
E13. Capability "Search Multi-stop Flight" (inside E4)
E14. Capability "Manage Flight-related Availability Restrictions" (inside E3)
E15. Capability "Search Rebook Flight" (inside E4)
E16. Capability "Direct Sales Channel & Shopping" (inside E1)
E17. Capability "Search & Offer Product" (inside E16)
E18. Capability "Execute Book On Hold" (inside E4)
E19. Capability "Create Reservation" (inside E1)
E20. Capability "Manage Booking" (inside E16)
E21. Capability "Service List" (inside E4)
E22. Capability "Sales Channel Management" (inside E1)
E23. Capability "Manage Order" (inside E16)
E24. Capability "Define Sales Channel Strategy" (inside E22)
E25. Capability "Manage Sales Channel" (inside E22)

Relationships:
R1. Realization from E19 to E16
R2. Realization from E19 to E4
