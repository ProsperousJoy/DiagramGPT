Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 26 relationships.
Title: EDI Database App View

Elements:
E1. BusinessActor "HBX Staff"
E2. BusinessService "Benefit Enrollment Admin"
E3. ApplicationProcess "Enrollment Chain of Responsibility"
E4. ApplicationService "Enrollment EDI Data Management"
E5. DataObject "Benefit Enrollment Transaction"
E6. ApplicationProcess "Reducer" (inside E3)
E7. ApplicationProcess "Enricher" (inside E3)
E8. ApplicationProcess "Persister" (inside E3)
E9. ApplicationProcess "Publisher" (inside E3)
E10. ApplicationService "EDI Transform Service"
E11. DataObject "Member Enrollment Data"
E12. DataObject "SHOP Group Data"
E13. DataObject "Transaction Journal Data"
E14. ApplicationComponent "EDI CODEC"
E15. Artifact "Event CV Doc"
E16. Artifact "Member Database Collections"
E17. Artifact "Benefit Enrollment Database Collections"
E18. Artifact "Carrier and Benefit Product Collections"
E19. Artifact "Employer Database Collections"
E20. Artifact "EDI Transactions Database Collections"
E21. Artifact "ASC X12 834 XML"
E22. TechnologyService "Database Management"
E23. SystemSoftware "MongoDB"

Relationships:
R1. Realization from E14 to E10
R2. Realization from E15 to E5
R3. Access with accessType=Write from E22 to E16
R4. Access with accessType=Write from E22 to E17
R5. Access with accessType=Write from E22 to E19
R6. Access with accessType=Write from E22 to E20
R7. Realization from E23 to E22
R8. Realization from E16 to E11
R9. Realization from E19 to E12
R10. Realization from E20 to E13
R11. Realization from E17 to E11
R12. Access with accessType=Write from E3 to E11
R13. Access with accessType=Write from E3 to E12
R14. Access with accessType=Write from E3 to E13
R15. Flow from E6 to E7
R16. Access with accessType=Write from E6 to E5
R17. Flow from E7 to E8
R18. Flow from E8 to E9
R19. Serving from E2 to E1
R20. Access with accessType=Write from E4 to E11
R21. Serving from E4 to E2
R22. Access with accessType=Write from E4 to E12
R23. Access with accessType=Write from E4 to E13
R24. Serving from E10 to E9
R25. Realization from E18 to E11
R26. Realization from E21 to E14
