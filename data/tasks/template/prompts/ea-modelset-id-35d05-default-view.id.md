Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 39 elemen dan 34 hubungan.
Judul: Default View

Elemen:
E1. DataObject "Hardcoded JSON document"
E2. ApplicationInterface "Required fields mock API"
E3. ApplicationInterface "solid-auth-client"
E4. BusinessActor "Guest"
E5. ApplicationCollaboration "Profile synchronization"
E6. ApplicationInterface "Property Management System Interface"
E7. ApplicationComponent "Guest Portal Application"
E8. ApplicationComponent "Property Management System"
E9. ApplicationInterface "Guest Portal Application Interface"
E10. BusinessActor "Guest"
E11. BusinessActor "Hotel"
E12. ApplicationComponent "Guest Solid Pod"
E13. Grouping "Reservation" (di dalam E12)
E14. DataObject "reservations" (di dalam E13)
E15. Grouping "Profile" (di dalam E12)
E16. Product "Guest information CSV file"
E17. DataObject "inboxes" (di dalam E13)
E18. DataObject "guest profile" (di dalam E15)
E19. DataObject "privacy tokens" (di dalam E13)
E20. ApplicationComponent "Hotel Solid Pod"
E21. BusinessActor "Authorities"
E22. Grouping "Reservation" (di dalam E20)
E23. DataObject "reservations" (di dalam E22)
E24. Grouping "Profile" (di dalam E20)
E25. DataObject "hotel info" (di dalam E24)
E26. DataObject "booking requests" (di dalam E22)
E27. DataObject "local profiles" (di dalam E24)
E28. DataObject "inboxes" (di dalam E22)
E29. DataObject "data protection profiles" (di dalam E24)
E30. DataObject "privacy tokens" (di dalam E22)
E31. ApplicationCollaboration "Gather required fields (booking, check-in)"
E32. ApplicationCollaboration "Gather required fields (offline check-in)"
E33. ApplicationCollaboration "Solid profile synchronization"
E34. ApplicationCollaboration "Hotel profile synchronization"
E35. DataObject "rooms" (di dalam E22)
E36. ApplicationComponent "Solid Profile Editor"
E37. ApplicationInterface "Solid Profile Editor Interface"
E38. BusinessActor "Guest"
E39. BusinessActor "Hotel"

Hubungan:
R1. Aggregation dari E32 ke E8
R2. Aggregation dari E32 ke E36
R3. Composition dari E7 ke E9
R4. Access dengan accessType=Write dari E7 ke E13
R5. Access dengan accessType=Write dari E7 ke E18
R6. Access dengan accessType=Write dari E7 ke E26
R7. Access dengan accessType=Write dari E7 ke E28
R8. Access dengan accessType=Read dari E7 ke E35
R9. Access dengan accessType=Write dari E2 ke E1
R10. Serving dari E2 ke E8
R11. Serving dari E2 ke E7
R12. Serving dari E3 ke E7
R13. Serving dari E3 ke E4
R14. Composition dari E8 ke E6
R15. Access dengan accessType=Write dari E8 ke E22
R16. Access dengan accessType=Write dari E8 ke E24
R17. Access dengan accessType=Write dari E8 ke E17
R18. Serving dari E9 ke E10
R19. Serving dari E6 ke E11
R20. Serving dari E37 ke E38
R21. Serving dari E37 ke E39
R22. Aggregation dari E31 ke E7
R23. Aggregation dari E31 ke E36
R24. Aggregation dari E5 ke E7
R25. Aggregation dari E5 ke E8
R26. Aggregation dari E34 ke E8
R27. Aggregation dari E34 ke E36
R28. Serving dari E11 ke E21
R29. Composition dari E36 ke E37
R30. Access dengan accessType=Write dari E36 ke E18
R31. Access dengan accessType=Write dari E36 ke E27
R32. Access dengan accessType=Write dari E36 ke E29
R33. Aggregation dari E33 ke E7
R34. Aggregation dari E33 ke E36
