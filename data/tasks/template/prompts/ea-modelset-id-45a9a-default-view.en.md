Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 34 relationships.
Title: Default View

Elements:
E1. group "Business layer"
E2. BusinessActor "Sue" (inside E1)
E3. BusinessRole "Open day planner" (inside E1)
E4. BusinessProcess "Open Day Planning" (inside E1)
E5. BusinessProcess "Confirm room bookings" (inside E4)
E6. BusinessProcess "E-mail staff" (inside E4)
E7. BusinessProcess "Book catering" (inside E4)
E8. BusinessProcess "Check and update signage" (inside E4)
E9. BusinessProcess "Print PGCE" (inside E4)
E10. BusinessProcess "Send update to subject staff" (inside E1)
E11. BusinessProcess "Wait for responses from academics" (inside E1)
E12. BusinessProcess "Print Open Day register" (inside E1)
E13. BusinessEvent "2 months prior to open day" (inside E1)
E14. BusinessProcess "Create marketing list" (inside E4)
E15. BusinessProcess "Attach marketing list to event" (inside E4)
E16. BusinessProcess "E-mail marketing list" (inside E4)
E17. BusinessProcess "Add planning tasks" (inside E4)
E18. BusinessProcess "Update materials" (inside E4)
E19. group "Application layer (services)"
E20. ApplicationService "E-mail service" (inside E19)
E21. ApplicationService "Marketing Service" (inside E19)
E22. ApplicationService "CRM e-mail service" (inside E19)
E23. ApplicationService "Print Open Day register Service" (inside E19)
E24. group "Application layer (applications)"
E25. ApplicationComponent "MS exchange" (inside E24)
E26. ApplicationComponent "CRM package" (inside E24)
E27. group "Infrastructure"
E28. Device "Heron server" (inside E27)
E29. Device "Grouse Server" (inside E27)
E30. Node "Roehampton_university_of_surrey_MSCRM" (inside E29)
E31. Node "SDB7" (inside E28)

Relationships:
R1. TriggeringRelationship from E13 to E4
R2. TriggeringRelationship from E4 to E10
R3. TriggeringRelationship from E5 to E6
R4. TriggeringRelationship from E5 to E14
R5. TriggeringRelationship from E6 to E7
R6. TriggeringRelationship from E7 to E8
R7. TriggeringRelationship from E8 to E9
R8. TriggeringRelationship from E8 to E18
R9. TriggeringRelationship from E18 to E9
R10. TriggeringRelationship from E14 to E15
R11. TriggeringRelationship from E15 to E16
R12. TriggeringRelationship from E16 to E17
R13. TriggeringRelationship from E17 to E18
R14. TriggeringRelationship from E10 to E11
R15. TriggeringRelationship from E11 to E12
R16. AssignmentRelationship from E3 to E4
R17. AssignmentRelationship from E3 to E10
R18. AssignmentRelationship from E3 to E11
R19. AssignmentRelationship from E3 to E12
R20. AssignmentRelationship from E2 to E3
R21. UsedByRelationship from E20 to E6
R22. UsedByRelationship from E20 to E5
R23. UsedByRelationship from E20 to E10
R24. UsedByRelationship from E23 to E12
R25. UsedByRelationship from E21 to E14
R26. UsedByRelationship from E21 to E15
R27. UsedByRelationship from E21 to E17
R28. UsedByRelationship from E22 to E16
R29. RealisationRelationship from E25 to E20
R30. RealisationRelationship from E26 to E23
R31. RealisationRelationship from E26 to E22
R32. RealisationRelationship from E26 to E21
R33. UsedByRelationship from E30 to E26
R34. UsedByRelationship from E31 to E25
