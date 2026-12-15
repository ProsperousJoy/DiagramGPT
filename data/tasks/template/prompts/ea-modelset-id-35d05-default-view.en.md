Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 39 elements and 34 relationships.
Title: Default View

Elements:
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
E13. Grouping "Reservation" (inside E12)
E14. DataObject "reservations" (inside E13)
E15. Grouping "Profile" (inside E12)
E16. Product "Guest information CSV file"
E17. DataObject "inboxes" (inside E13)
E18. DataObject "guest profile" (inside E15)
E19. DataObject "privacy tokens" (inside E13)
E20. ApplicationComponent "Hotel Solid Pod"
E21. BusinessActor "Authorities"
E22. Grouping "Reservation" (inside E20)
E23. DataObject "reservations" (inside E22)
E24. Grouping "Profile" (inside E20)
E25. DataObject "hotel info" (inside E24)
E26. DataObject "booking requests" (inside E22)
E27. DataObject "local profiles" (inside E24)
E28. DataObject "inboxes" (inside E22)
E29. DataObject "data protection profiles" (inside E24)
E30. DataObject "privacy tokens" (inside E22)
E31. ApplicationCollaboration "Gather required fields (booking, check-in)"
E32. ApplicationCollaboration "Gather required fields (offline check-in)"
E33. ApplicationCollaboration "Solid profile synchronization"
E34. ApplicationCollaboration "Hotel profile synchronization"
E35. DataObject "rooms" (inside E22)
E36. ApplicationComponent "Solid Profile Editor"
E37. ApplicationInterface "Solid Profile Editor Interface"
E38. BusinessActor "Guest"
E39. BusinessActor "Hotel"

Relationships:
R1. Aggregation from E32 to E8
R2. Aggregation from E32 to E36
R3. Composition from E7 to E9
R4. Access with accessType=Write from E7 to E13
R5. Access with accessType=Write from E7 to E18
R6. Access with accessType=Write from E7 to E26
R7. Access with accessType=Write from E7 to E28
R8. Access with accessType=Read from E7 to E35
R9. Access with accessType=Write from E2 to E1
R10. Serving from E2 to E8
R11. Serving from E2 to E7
R12. Serving from E3 to E7
R13. Serving from E3 to E4
R14. Composition from E8 to E6
R15. Access with accessType=Write from E8 to E22
R16. Access with accessType=Write from E8 to E24
R17. Access with accessType=Write from E8 to E17
R18. Serving from E9 to E10
R19. Serving from E6 to E11
R20. Serving from E37 to E38
R21. Serving from E37 to E39
R22. Aggregation from E31 to E7
R23. Aggregation from E31 to E36
R24. Aggregation from E5 to E7
R25. Aggregation from E5 to E8
R26. Aggregation from E34 to E8
R27. Aggregation from E34 to E36
R28. Serving from E11 to E21
R29. Composition from E36 to E37
R30. Access with accessType=Write from E36 to E18
R31. Access with accessType=Write from E36 to E27
R32. Access with accessType=Write from E36 to E29
R33. Aggregation from E33 to E7
R34. Aggregation from E33 to E36
