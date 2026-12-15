Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 34 hubungan.
Judul: Default View

Elemen:
E1. group "Business layer"
E2. BusinessActor "Sue" (di dalam E1)
E3. BusinessRole "Open day planner" (di dalam E1)
E4. BusinessProcess "Open Day Planning" (di dalam E1)
E5. BusinessProcess "Confirm room bookings" (di dalam E4)
E6. BusinessProcess "E-mail staff" (di dalam E4)
E7. BusinessProcess "Book catering" (di dalam E4)
E8. BusinessProcess "Check and update signage" (di dalam E4)
E9. BusinessProcess "Print PGCE" (di dalam E4)
E10. BusinessProcess "Send update to subject staff" (di dalam E1)
E11. BusinessProcess "Wait for responses from academics" (di dalam E1)
E12. BusinessProcess "Print Open Day register" (di dalam E1)
E13. BusinessEvent "2 months prior to open day" (di dalam E1)
E14. BusinessProcess "Create marketing list" (di dalam E4)
E15. BusinessProcess "Attach marketing list to event" (di dalam E4)
E16. BusinessProcess "E-mail marketing list" (di dalam E4)
E17. BusinessProcess "Add planning tasks" (di dalam E4)
E18. BusinessProcess "Update materials" (di dalam E4)
E19. group "Application layer (services)"
E20. ApplicationService "E-mail service" (di dalam E19)
E21. ApplicationService "Marketing Service" (di dalam E19)
E22. ApplicationService "CRM e-mail service" (di dalam E19)
E23. ApplicationService "Print Open Day register Service" (di dalam E19)
E24. group "Application layer (applications)"
E25. ApplicationComponent "MS exchange" (di dalam E24)
E26. ApplicationComponent "CRM package" (di dalam E24)
E27. group "Infrastructure"
E28. Device "Heron server" (di dalam E27)
E29. Device "Grouse Server" (di dalam E27)
E30. Node "Roehampton_university_of_surrey_MSCRM" (di dalam E29)
E31. Node "SDB7" (di dalam E28)

Hubungan:
R1. TriggeringRelationship dari E13 ke E4
R2. TriggeringRelationship dari E4 ke E10
R3. TriggeringRelationship dari E5 ke E6
R4. TriggeringRelationship dari E5 ke E14
R5. TriggeringRelationship dari E6 ke E7
R6. TriggeringRelationship dari E7 ke E8
R7. TriggeringRelationship dari E8 ke E9
R8. TriggeringRelationship dari E8 ke E18
R9. TriggeringRelationship dari E18 ke E9
R10. TriggeringRelationship dari E14 ke E15
R11. TriggeringRelationship dari E15 ke E16
R12. TriggeringRelationship dari E16 ke E17
R13. TriggeringRelationship dari E17 ke E18
R14. TriggeringRelationship dari E10 ke E11
R15. TriggeringRelationship dari E11 ke E12
R16. AssignmentRelationship dari E3 ke E4
R17. AssignmentRelationship dari E3 ke E10
R18. AssignmentRelationship dari E3 ke E11
R19. AssignmentRelationship dari E3 ke E12
R20. AssignmentRelationship dari E2 ke E3
R21. UsedByRelationship dari E20 ke E6
R22. UsedByRelationship dari E20 ke E5
R23. UsedByRelationship dari E20 ke E10
R24. UsedByRelationship dari E23 ke E12
R25. UsedByRelationship dari E21 ke E14
R26. UsedByRelationship dari E21 ke E15
R27. UsedByRelationship dari E21 ke E17
R28. UsedByRelationship dari E22 ke E16
R29. RealisationRelationship dari E25 ke E20
R30. RealisationRelationship dari E26 ke E23
R31. RealisationRelationship dari E26 ke E22
R32. RealisationRelationship dari E26 ke E21
R33. UsedByRelationship dari E30 ke E26
R34. UsedByRelationship dari E31 ke E25
