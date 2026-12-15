Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 64 elements and 58 relationships.
Title: Insured Component View

Elements:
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

Relationships:
R1. Composition from E25 to E34
R2. Composition from E25 to E30
R3. Composition from E30 to E39
R4. Composition from E41 to E39
R5. Specialization from E48 to E39
R6. Specialization from E52 to E39
R7. Specialization from E19 to E25
R8. Specialization from E20 to E25
R9. Aggregation from E46 to E34
R10. Specialization from E26 to E41
R11. Specialization from E50 to E41
R12. Specialization from E36 to E41
R13. Specialization from E27 to E41
R14. Composition from E16 to E17
R15. Composition from E16 to E23
R16. Composition from E32 to E32 "within"
R17. Composition from E32 to E23
R18. Composition from E24 to E33
R19. Aggregation from E24 to E17
R20. Composition from E24 to E23
R21. Aggregation from E24 to E25
R22. Specialization from E31 to E32
R23. Specialization from E37 to E32
R24. Composition from E33 to E44
R25. Composition from E33 to E43
R26. Specialization from E63 to E44
R27. Specialization from E54 to E41
R28. Specialization from E64 to E44
R29. Specialization from E56 to E44
R30. Specialization from E62 to E44
R31. Specialization from E51 to E43
R32. Specialization from E59 to E43
R33. Specialization from E55 to E43
R34. Specialization from E60 to E44
R35. Specialization from E28 to E32
R36. Specialization from E57 to E39
R37. Specialization from E29 to E41
R38. Specialization from E58 to E41
R39. Specialization from E61 to E39
R40. Specialization from E42 to E41
R41. Specialization from E45 to E41
R42. Specialization from E47 to E39
R43. Composition from E35 to E41
R44. Composition from E35 to E30
R45. Composition from E11 to E12
R46. Aggregation from E11 to E4
R47. Composition from E12 to E3
R48. Specialization from E1 to E12
R49. Specialization from E2 to E12
R50. Composition from E13 to E10
R51. Composition from E13 to E15
R52. Composition from E4 to E4
R53. Composition from E18 to E11
R54. Composition from E18 to E25
R55. Composition from E38 to E34
R56. Specialization from E40 to E39
R57. Specialization from E49 to E41
R58. Specialization from E53 to E49
