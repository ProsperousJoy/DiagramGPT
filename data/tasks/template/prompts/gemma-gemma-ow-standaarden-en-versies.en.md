Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 66 elements and 15 relationships.
Title: OW Standaarden en -versies

Elements:
E1. Grouping "Eindproduct"
E2. Constraint "Verzoeksroutering API-standaard" (inside E1)
E3. Constraint "Verzoek afhandelen API-standaard" (inside E1)
E4. ApplicationInterface "Verzoek afhandelen API"
E5. Constraint "Verzoeksroutering API-standaard (actueel)" (inside E2)
E6. Constraint "Verzoek afhandelen API-standaard (actueel)" (inside E3)
E7. Constraint "Omgevingsdocument presenteren API-standaard" (inside E1)
E8. Constraint "OW-validateservice API-standaard" (inside E1)
E9. ApplicationInterface "Omgevingsdocumenten Presenteren API"
E10. ApplicationInterface "OW-validatieservice API"
E11. Constraint "Omgevingsdocument presenteren API-standaard (actueel)" (inside E7)
E12. Constraint "OW-validateservice API-standaard (actueel)" (inside E8)
E13. Constraint "Toepasbare Regels verifiëren API-standaard" (inside E1)
E14. Constraint "Behandeldienst configuratie beheren API-standaard" (inside E1)
E15. ApplicationInterface "Toepasbare Regels verifiëren API"
E16. ApplicationInterface "Behandeldienst configuratie beheren API"
E17. Constraint "Toepasbare Regels verifiëren API-standaard (actueel)" (inside E13)
E18. Constraint "Behandeldienst configuratie beheren API-standaard (actueel)" (inside E14)
E19. Constraint "Geo-validatieservice API-standaard" (inside E1)
E20. Constraint "Omgevingsdocument Toepasbaar opvragen API-standaard" (inside E1)
E21. ApplicationInterface "Geo-validatieservice API"
E22. Constraint "Geo-validatieservice API-standaard (actueel)" (inside E19)
E23. Constraint "Omgevingsdocument Toepasbaar opvragen API-standaard (actueel)" (inside E20)
E24. Constraint "Verzoeknotificatie ontvangen ebMS-standaard" (inside E1)
E25. Constraint "Omgevingsdocument downloaden API-standaard" (inside E1)
E26. ApplicationInterface "Verzoeknotificatie ontvangen ebMS"
E27. Constraint "Verzoeknotificatie ontvangen ebMS-standaard (actueel)" (inside E24)
E28. Constraint "Omgevingsdocument downloaden API-standaard (actueel)" (inside E25)
E29. Constraint "3PAS API-standaard" (inside E1)
E30. Constraint "Catalogus opvragen API-standaard" (inside E1)
E31. ApplicationInterface "3PAS API"
E32. ApplicationInterface "Catalogus opvragen API"
E33. Constraint "3PAS API-standaard (actueel)" (inside E29)
E34. Constraint "Catalogus opvragen API-standaard (actueel)" (inside E30)
E35. Constraint "Samenwerkfunctionaliteit API-standaard" (inside E1)
E36. Constraint "Ruimtelijke plannen opvragen API-standaard" (inside E1)
E37. ApplicationInterface "Samenwerkfunctionaliteit API"
E38. Constraint "Samenwerkfunctionaliteit API-standaard (actueel)" (inside E35)
E39. Constraint "Ruimtelijke plannen opvragen API-standaard (actueel)" (inside E36)
E40. Constraint "Verzoek indienen API-standaard" (inside E1)
E41. Constraint "CPA aanbieden API-standaard" (inside E1)
E42. Constraint "Verzoek indienen API-standaard (actueel)" (inside E40)
E43. Constraint "CPA aanbieden API-standaard (actueel)" (inside E41)
E44. Constraint "Samengestelde registratie toepasbare regels services API-standaard" (inside E1)
E45. Constraint "Omgevingsdocument aanbieden ebMS-standaard" (inside E1)
E46. ApplicationInterface "Samengestelde Registratie Toepasbare Regels Services API"
E47. ApplicationInterface "Omgevingsdocument aanbieden ebMS"
E48. Constraint "Samengestelde registratie toepasbare regels services API-standaard (actueel)" (inside E44)
E49. Constraint "Omgevingsdocument aanbieden ebMS-standaard (actueel)" (inside E45)
E50. Constraint "Uitvoeren gegevens Toepasbare Regels API-standaard" (inside E1)
E51. Constraint "Omgevingsdocument verbeelden API-standaard" (inside E1)
E52. Constraint "Uitvoeren gegevens Toepasbare Regels API-standaard (actueel)" (inside E50)
E53. Constraint "Omgevingsdocument verbeelden API-standaard (actueel)" (inside E51)
E54. Constraint "Register Toepasbare Regels (RTR) raadplegen API-standaard" (inside E1)
E55. Constraint "Regels bij activiteiten API-standaard" (inside E1)
E56. ApplicationInterface "Regels bij activiteiten API"
E57. Constraint "Register Toepasbare Regels (RTR) raadplegen API-standaard (actueel)" (inside E54)
E58. Constraint "Regels bij activiteiten API-standaard (actueel)" (inside E55)
E59. Constraint "Omgevingsoverleg configuratie beheren API-standaard" (inside E1)
E60. Constraint "Toepasbare Regels aanleveren ebMS-standaard" (inside E1)
E61. ApplicationInterface "Omgevingsoverleg configuratie beheren API"
E62. ApplicationInterface "Toepasbare Regels aanleveren ebMS"
E63. Constraint "Omgevingsoverleg configuratie beheren API-standaard (actueel)" (inside E59)
E64. Constraint "Toepasbare Regels aanleveren ebMS-standaard (actueel)" (inside E60)
E65. Constraint "Uitvoeren services API-standaard" (inside E1)
E66. Constraint "Uitvoeren services API-standaard (actueel)" (inside E65)

Relationships:
R1. Realization from E4 to E3
R2. Realization from E10 to E8
R3. Realization from E16 to E14
R4. Realization from E32 to E30 "Aanbevolen"
R5. Realization from E47 to E45 "Verplicht"
R6. Realization from E56 to E55 "Aanbevolen"
R7. Realization from E62 to E60
R8. Realization from E9 to E7
R9. Realization from E15 to E13
R10. Realization from E21 to E19
R11. Realization from E26 to E24
R12. Realization from E31 to E29
R13. Realization from E37 to E35
R14. Realization from E46 to E44
R15. Realization from E61 to E59
