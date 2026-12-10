Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 64 elemen dan 58 hubungan.
Judul: Insured Component View

Elemen:
E1. DataObject "individual_policy"
E2. DataObject "group_policy"
E3. DataObject "insurance_provider"
E4. DataObject "agreement_item"
E5. DataObject "group_health_policy"
E6. DataObject "group_life_policy"
E7. DataObject "group_dental_policy"
E8. DataObject "group_disability_policy"
E9. DataObject "group_vision_policy"
E10. DataObject "coverage_kind (major medical, dental)"
E11. DataObject "agreement"
E12. DataObject "policy"
E13. DataObject "enrollment_election"
E14. DataObject "insured_organization"
E15. DataObject "coverage_level"
E16. DataObject "enrollment_journal"
E17. DataObject "transaction_detail"
E18. DataObject "agreement_role"
E19. DataObject "person_party"
E20. DataObject "organization_party"
E21. DataObject "enrollment"
E22. DataObject "care_provider_selection"
E23. DataObject "hbx"
E24. DataObject "transaction"
E25. DataObject "party"
E26. DataObject "employment"
E27. DataObject "insured_primary_member"
E28. DataObject "day_enrollment_period"
E29. DataObject "insured_survivor_member"
E30. DataObject "party_role"
E31. DataObject "month_enrollment_period"
E32. DataObject "enrollment_period"
E33. DataObject "transaction_kind"
E34. DataObject "insurance_product"
E35. DataObject "party_relationship"
E36. DataObject "insured_responsible_party"
E37. DataObject "annual_enrollment_period"
E38. DataObject "insurance_rate"
E39. DataObject "party_role_kind"
E40. DataObject "insurance_sponsor"
E41. DataObject "party_relationship_kind"
E42. DataObject "cobra_primary_member"
E43. DataObject "organization_transaction"
E44. DataObject "enrollment_transaction"
E45. DataObject "insurance_primary_contact"
E46. DataObject "insurer"
E47. DataObject "employer"
E48. DataObject "employee"
E49. DataObject "household_member"
E50. DataObject "broker_agency"
E51. DataObject "add_party_transaction"
E52. DataObject "spouse"
E53. DataObject "family_dependency"
E54. DataObject "parent_organization"
E55. DataObject "update_party_transaction"
E56. DataObject "enroll_transaction"
E57. DataObject "child"
E58. DataObject "subsidiary"
E59. DataObject "terminate_party_transaction"
E60. DataObject "update_enroll_transaction"
E61. DataObject "contact"
E62. DataObject "reinstate_enroll_transaction"
E63. DataObject "terminate_enroll_transaction"
E64. DataObject "effectuate_enroll_transaction"

Hubungan:
R1. Composition dari E25 ke E34
R2. Composition dari E25 ke E30
R3. Composition dari E30 ke E39
R4. Composition dari E41 ke E39
R5. Specialization dari E48 ke E39
R6. Specialization dari E52 ke E39
R7. Specialization dari E19 ke E25
R8. Specialization dari E20 ke E25
R9. Aggregation dari E46 ke E34
R10. Specialization dari E26 ke E41
R11. Specialization dari E50 ke E41
R12. Specialization dari E36 ke E41
R13. Specialization dari E27 ke E41
R14. Composition dari E16 ke E17
R15. Composition dari E16 ke E23
R16. Composition dari E32 ke E32 "within"
R17. Composition dari E32 ke E23
R18. Composition dari E24 ke E33
R19. Aggregation dari E24 ke E17
R20. Composition dari E24 ke E23
R21. Aggregation dari E24 ke E25
R22. Specialization dari E31 ke E32
R23. Specialization dari E37 ke E32
R24. Composition dari E33 ke E44
R25. Composition dari E33 ke E43
R26. Specialization dari E63 ke E44
R27. Specialization dari E54 ke E41
R28. Specialization dari E64 ke E44
R29. Specialization dari E56 ke E44
R30. Specialization dari E62 ke E44
R31. Specialization dari E51 ke E43
R32. Specialization dari E59 ke E43
R33. Specialization dari E55 ke E43
R34. Specialization dari E60 ke E44
R35. Specialization dari E28 ke E32
R36. Specialization dari E57 ke E39
R37. Specialization dari E29 ke E41
R38. Specialization dari E58 ke E41
R39. Specialization dari E61 ke E39
R40. Specialization dari E42 ke E41
R41. Specialization dari E45 ke E41
R42. Specialization dari E47 ke E39
R43. Composition dari E35 ke E41
R44. Composition dari E35 ke E30
R45. Composition dari E11 ke E12
R46. Aggregation dari E11 ke E4
R47. Composition dari E12 ke E3
R48. Specialization dari E1 ke E12
R49. Specialization dari E2 ke E12
R50. Composition dari E13 ke E10
R51. Composition dari E13 ke E15
R52. Composition dari E4 ke E4
R53. Composition dari E18 ke E11
R54. Composition dari E18 ke E25
R55. Composition dari E38 ke E34
R56. Specialization dari E40 ke E39
R57. Specialization dari E49 ke E41
R58. Specialization dari E53 ke E49
