Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 46 elements and 56 relationships.
Title: Ground Ops Activity Diagram

Elements:
E1. BusinessActor "Baggage"
E2. BusinessProcess "Redirect Baggage" (inside E1)
E3. BusinessProcess "Reconcile Baggage" (inside E1)
E4. AndJunction "Junction" (inside E1)
E5. BusinessProcess "Accept Baggage" (inside E1)
E6. Artifact "Baggage Tag" (inside E1)
E7. BusinessEvent "Check-in Completed" (inside E1)
E8. BusinessEvent "Boarding Completed" (inside E1)
E9. AndJunction "Junction" (inside E1)
E10. OrJunction "Baggage to check in?" (inside E1)
E11. BusinessActor "Passenger"
E12. DataObject "ETL"
E13. DataObject "PTM"
E14. BusinessProcess "Check-in Passenger" (inside E11)
E15. BusinessActor "Gate Agent" (inside E11)
E16. BusinessProcess "Boarding" (inside E11)
E17. Artifact "TPL"
E18. DataObject "PSM"
E19. Artifact "Ticket"
E20. Artifact "Boarding Card"
E21. BusinessProcess "Post Check-in"
E22. Artifact "PIL"
E23. BusinessProcess "Pre-Checkin"
E24. BusinessEvent "Check-in Open"
E25. BusinessEvent "On Load Complete"
E26. AndJunction "Junction"
E27. BusinessActor "Aircraft"
E28. BusinessObject "Passenger Load Information" (inside E27)
E29. BusinessObject "Baggage Load Information" (inside E27)
E30. Artifact "ADL" (inside E27)
E31. Artifact "PNL" (inside E27)
E32. BusinessObject "Last Minute Changes" (inside E27)
E33. DataObject "CPM" (inside E27)
E34. BusinessProcess "Aircraft Departure Operations" (inside E27)
E35. DataObject "LDM" (inside E27)
E36. BusinessProcess "Plan On Load" (inside E27)
E37. BusinessProcess "Provide Load Information" (inside E27)
E38. BusinessProcess "Control On Load" (inside E27)
E39. BusinessObject "Freight Load Information" (inside E27)
E40. DataObject "UCM" (inside E27)
E41. Artifact "Load Instruction Report" (inside E27)
E42. Artifact "Notification to Captain" (inside E27)
E43. Artifact "Last Minute Changes" (inside E27)
E44. Artifact "Load Sheet" (inside E27)
E45. BusinessProcess "Aircraft Servicing Operations" (inside E27)
E46. AndJunction "Junction" (inside E27)

Relationships:
R1. Triggering from E2 to E4
R2. Triggering from E5 to E7
R3. Access with accessType=Write from E5 to E29
R4. Access with accessType=Write from E5 to E6
R5. Triggering from E10 to E5 "[has baggage to check in]"
R6. Triggering from E10 to E7 "[has NO baggage to check in]"
R7. Triggering from E7 to E16
R8. Triggering from E7 to E4
R9. Triggering from E3 to E9
R10. Triggering from E9 to E8
R11. Triggering from E8 to E21
R12. Triggering from E4 to E3
R13. Association from E11 to E20
R14. Association from E11 to E19
R15. Association from E11 to E1
R16. Access with accessType=Read from E14 to E19
R17. Access with accessType=Read from E14 to E20
R18. Triggering from E14 to E10
R19. Access with accessType=Write from E14 to E28
R20. Triggering from E16 to E9
R21. Access with accessType=Write from E16 to E32
R22. Assignment from E15 to E14
R23. Assignment from E15 to E16
R24. Assignment from E15 to E21
R25. Triggering from E23 to E24
R26. Access with accessType=Write from E23 to E30
R27. Access with accessType=Write from E23 to E31
R28. Triggering from E45 to E46
R29. Triggering from E46 to E34
R30. Triggering from E36 to E38
R31. Access with accessType=Read from E36 to E39
R32. Access with accessType=Write from E36 to E41
R33. Access with accessType=Read from E36 to E29
R34. Access with accessType=Read from E36 to E28
R35. Access with accessType=Read from E36 to E30
R36. Access with accessType=Read from E36 to E31
R37. Triggering from E38 to E37
R38. Access with accessType=Read from E38 to E32
R39. Triggering from E37 to E25
R40. Access with accessType=Write from E37 to E43
R41. Access with accessType=Write from E37 to E42
R42. Access with accessType=Write from E37 to E44
R43. Access with accessType=Write from E37 to E33
R44. Access with accessType=Write from E37 to E35
R45. Access with accessType=Write from E37 to E40
R46. Triggering from E24 to E14
R47. Triggering from E26 to E2
R48. Triggering from E26 to E45
R49. Triggering from E26 to E23
R50. Triggering from E25 to E46
R51. Triggering from E21 to E46
R52. Access with accessType=Write from E21 to E22
R53. Access with accessType=Write from E21 to E12
R54. Access with accessType=Write from E21 to E17
R55. Access with accessType=Write from E21 to E18
R56. Access with accessType=Write from E21 to E13
