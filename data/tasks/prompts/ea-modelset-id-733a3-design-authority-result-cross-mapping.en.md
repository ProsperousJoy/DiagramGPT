Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 8 relationships.
Title: Design Authority Result Cross Mapping

Elements:
E1. Label (no label)
E2. Label (no label)
E3. ApplicationComponent "Application Component 2"
E4. ApplicationComponent "Application Component 3"
E5. Outcome "Outcome - DA Meeting Result - PPM ID - 20210527"
E6. Assessment "Assessment - DA Review Criteria (1)"
E7. Assessment "Assessment - DA Review Criteria (2)"
E8. WorkPackage "Work Package - PPM ID - Project Name"
E9. Outcome "Outcome - DA Meeting Result - PPM ID - 20211220"

Relationships:
R1. Association from E5 to E8
R2. Association from E6 to E5
R3. Association from E6 to E9
R4. Association from E7 to E5
R5. Association from E7 to E9
R6. Realization from E8 to E3 "Implement"
R7. Realization from E8 to E4 "Decommission"
R8. Association from E9 to E8
