Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 46 elemen dan 56 hubungan.
Judul: Ground Ops Activity Diagram

Elemen:
E1. BusinessActor "Baggage"
E2. BusinessProcess "Redirect Baggage" (di dalam E1)
E3. BusinessProcess "Reconcile Baggage" (di dalam E1)
E4. AndJunction "Junction" (di dalam E1)
E5. BusinessProcess "Accept Baggage" (di dalam E1)
E6. Artifact "Baggage Tag" (di dalam E1)
E7. BusinessEvent "Check-in Completed" (di dalam E1)
E8. BusinessEvent "Boarding Completed" (di dalam E1)
E9. AndJunction "Junction" (di dalam E1)
E10. OrJunction "Baggage to check in?" (di dalam E1)
E11. BusinessActor "Passenger"
E12. DataObject "ETL"
E13. DataObject "PTM"
E14. BusinessProcess "Check-in Passenger" (di dalam E11)
E15. BusinessActor "Gate Agent" (di dalam E11)
E16. BusinessProcess "Boarding" (di dalam E11)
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
E28. BusinessObject "Passenger Load Information" (di dalam E27)
E29. BusinessObject "Baggage Load Information" (di dalam E27)
E30. Artifact "ADL" (di dalam E27)
E31. Artifact "PNL" (di dalam E27)
E32. BusinessObject "Last Minute Changes" (di dalam E27)
E33. DataObject "CPM" (di dalam E27)
E34. BusinessProcess "Aircraft Departure Operations" (di dalam E27)
E35. DataObject "LDM" (di dalam E27)
E36. BusinessProcess "Plan On Load" (di dalam E27)
E37. BusinessProcess "Provide Load Information" (di dalam E27)
E38. BusinessProcess "Control On Load" (di dalam E27)
E39. BusinessObject "Freight Load Information" (di dalam E27)
E40. DataObject "UCM" (di dalam E27)
E41. Artifact "Load Instruction Report" (di dalam E27)
E42. Artifact "Notification to Captain" (di dalam E27)
E43. Artifact "Last Minute Changes" (di dalam E27)
E44. Artifact "Load Sheet" (di dalam E27)
E45. BusinessProcess "Aircraft Servicing Operations" (di dalam E27)
E46. AndJunction "Junction" (di dalam E27)

Hubungan:
R1. Triggering dari E2 ke E4
R2. Triggering dari E5 ke E7
R3. Access dengan accessType=Write dari E5 ke E29
R4. Access dengan accessType=Write dari E5 ke E6
R5. Triggering dari E10 ke E5 "[has baggage to check in]"
R6. Triggering dari E10 ke E7 "[has NO baggage to check in]"
R7. Triggering dari E7 ke E16
R8. Triggering dari E7 ke E4
R9. Triggering dari E3 ke E9
R10. Triggering dari E9 ke E8
R11. Triggering dari E8 ke E21
R12. Triggering dari E4 ke E3
R13. Association dari E11 ke E20
R14. Association dari E11 ke E19
R15. Association dari E11 ke E1
R16. Access dengan accessType=Read dari E14 ke E19
R17. Access dengan accessType=Read dari E14 ke E20
R18. Triggering dari E14 ke E10
R19. Access dengan accessType=Write dari E14 ke E28
R20. Triggering dari E16 ke E9
R21. Access dengan accessType=Write dari E16 ke E32
R22. Assignment dari E15 ke E14
R23. Assignment dari E15 ke E16
R24. Assignment dari E15 ke E21
R25. Triggering dari E23 ke E24
R26. Access dengan accessType=Write dari E23 ke E30
R27. Access dengan accessType=Write dari E23 ke E31
R28. Triggering dari E45 ke E46
R29. Triggering dari E46 ke E34
R30. Triggering dari E36 ke E38
R31. Access dengan accessType=Read dari E36 ke E39
R32. Access dengan accessType=Write dari E36 ke E41
R33. Access dengan accessType=Read dari E36 ke E29
R34. Access dengan accessType=Read dari E36 ke E28
R35. Access dengan accessType=Read dari E36 ke E30
R36. Access dengan accessType=Read dari E36 ke E31
R37. Triggering dari E38 ke E37
R38. Access dengan accessType=Read dari E38 ke E32
R39. Triggering dari E37 ke E25
R40. Access dengan accessType=Write dari E37 ke E43
R41. Access dengan accessType=Write dari E37 ke E42
R42. Access dengan accessType=Write dari E37 ke E44
R43. Access dengan accessType=Write dari E37 ke E33
R44. Access dengan accessType=Write dari E37 ke E35
R45. Access dengan accessType=Write dari E37 ke E40
R46. Triggering dari E24 ke E14
R47. Triggering dari E26 ke E2
R48. Triggering dari E26 ke E45
R49. Triggering dari E26 ke E23
R50. Triggering dari E25 ke E46
R51. Triggering dari E21 ke E46
R52. Access dengan accessType=Write dari E21 ke E22
R53. Access dengan accessType=Write dari E21 ke E12
R54. Access dengan accessType=Write dari E21 ke E17
R55. Access dengan accessType=Write dari E21 ke E18
R56. Access dengan accessType=Write dari E21 ke E13
