Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 32 relationships.
Title: EDI CODEC View

Elements:
E1. ApplicationService "EDI Transform Service"
E2. Artifact "Enrollment CV Doc"
E3. ApplicationComponent "EDI CODEC"
E4. Artifact "ASC X12 834 XML"
E5. DataObject "Benefit Enrollment Transaction"
E6. DataObject "health_carrier_X individual_addition"
E7. DataObject "individual_addition"
E8. DataObject "edi_builder"
E9. DataObject "shop_addition"
E10. DataObject "dental_carrier_A individual_addition"
E11. DataObject "individual_audit"
E12. DataObject "shop_audit"
E13. DataObject "health_carrier_Y shop_change"
E14. DataObject "configuration_overrides"
E15. DataObject "individual_change"
E16. DataObject "shop_change"
E17. DataObject "health_carrier_Z shop_change"
E18. DataObject "individual_reinstatement"
E19. DataObject "shop_reinstatement"
E20. DataObject "individual_termination"
E21. DataObject "shop_termination"
E22. DataObject "base"
E23. DataObject "transaction_set_control_total"
E24. DataObject "incorrect_member_demographic"
E25. DataObject "additional_reporting_category"
E26. DataObject "incorrect_member_name"
E27. DataObject "tpa_broker_name"
E28. DataObject "payer"
E29. DataObject "member_level_detail"
E30. DataObject "member_mailing_address"
E31. DataObject "responsible_person"
E32. DataObject "sponsor_name"
E33. DataObject "health_coverage"

Relationships:
R1. Composition from E22 to E33
R2. Composition from E22 to E26
R3. Composition from E22 to E32
R4. Composition from E22 to E28
R5. Composition from E22 to E23
R6. Composition from E22 to E25
R7. Composition from E22 to E27
R8. Composition from E22 to E29
R9. Composition from E22 to E31
R10. Composition from E22 to E24
R11. Composition from E22 to E30
R12. Composition from E8 to E14
R13. Serving from E2 to E3
R14. Composition from E5 to E8
R15. Realization from E4 to E3
R16. Composition from E14 to E15
R17. Composition from E14 to E19
R18. Composition from E14 to E7
R19. Composition from E14 to E11
R20. Composition from E14 to E16
R21. Composition from E14 to E9
R22. Composition from E14 to E22
R23. Composition from E14 to E12
R24. Composition from E14 to E18
R25. Composition from E14 to E21
R26. Composition from E14 to E20
R27. Specialization from E6 to E7
R28. Specialization from E10 to E7
R29. Specialization from E13 to E16
R30. Specialization from E17 to E16
R31. Access with accessType=Write from E3 to E5
R32. Realization from E3 to E1
