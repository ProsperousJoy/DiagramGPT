Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 33 elemen dan 32 hubungan.
Judul: EDI CODEC View

Elemen:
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

Hubungan:
R1. Composition dari E22 ke E33
R2. Composition dari E22 ke E26
R3. Composition dari E22 ke E32
R4. Composition dari E22 ke E28
R5. Composition dari E22 ke E23
R6. Composition dari E22 ke E25
R7. Composition dari E22 ke E27
R8. Composition dari E22 ke E29
R9. Composition dari E22 ke E31
R10. Composition dari E22 ke E24
R11. Composition dari E22 ke E30
R12. Composition dari E8 ke E14
R13. Serving dari E2 ke E3
R14. Composition dari E5 ke E8
R15. Realization dari E4 ke E3
R16. Composition dari E14 ke E15
R17. Composition dari E14 ke E19
R18. Composition dari E14 ke E7
R19. Composition dari E14 ke E11
R20. Composition dari E14 ke E16
R21. Composition dari E14 ke E9
R22. Composition dari E14 ke E22
R23. Composition dari E14 ke E12
R24. Composition dari E14 ke E18
R25. Composition dari E14 ke E21
R26. Composition dari E14 ke E20
R27. Specialization dari E6 ke E7
R28. Specialization dari E10 ke E7
R29. Specialization dari E13 ke E16
R30. Specialization dari E17 ke E16
R31. Access dengan accessType=Write dari E3 ke E5
R32. Realization dari E3 ke E1
