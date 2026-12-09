Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 59 relationships.
Title: Dossier

Elements:
E1. Grouping "Informatiedomeinmodel Dossier"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. Label "Projectontwikkeling" (inside E2)
E6. DataObject "Contactmoment" (inside E1)
E7. Label "Relaties" (inside E2)
E8. Label "Overeenkomsten" (inside E2)
E9. Label "Vastgoed" (inside E2)
E10. Label "Dossier" (inside E2)
E11. Label "Onderhoud" (inside E2)
E12. DataObject "Zaak" (inside E1)
E13. DataObject "Informatieobject" (inside E1)
E14. Label "Woonruimteverdeling" (inside E2)
E15. Label "Energie" (inside E2)
E16. Label "Kwaliteit" (inside E2)
E17. DataObject "Zaakstatus" (inside E1)
E18. Label "Algemeen" (inside E2)
E19. DataObject "Zaakobject" (inside E1)
E20. DataObject "Zaakrol" (inside E1)
E21. DataObject "Relatie" (inside E1)
E22. DataObject "Contactgegeven" (inside E1)
E23. DataObject "Zaaktype" (inside E1)
E24. DataObject "Relatierol" (inside E1)
E25. DataObject "AuthentiekGegeven" (inside E1)
E26. DataObject "Procesrol" (inside E1)
E27. DataObject "Dossier" (inside E1)
E28. DataObject "Proces" (inside E1)
E29. DataObject "Processtap" (inside E1)

Relationships:
R1. Association with isDirected=true from E13 to E21 "relaties"
R2. Association with isDirected=true from E13 to E6 "contactmomenten"
R3. Association with isDirected=true from E13 to E12 "zaken"
R4. Association with isDirected=true from E13 to E27 "dossiers"
R5. Association with isDirected=true from E13 to E28 "processen"
R6. Association with isDirected=true from E13 to E13 "bijlagen"
R7. Association with isDirected=true from E13 to E13 "isBijlageVan"
R8. Association with isDirected=true from E13 to E13 "informatieobjecten"
R9. Association with isDirected=true from E13 to E19 "zaakobjecten"
R10. Association with isDirected=true from E23 to E21 "relatie"
R11. Association with isDirected=true from E23 to E12 "zaken"
R12. Association with isDirected=true from E23 to E17 "zaakstatussen"
R13. Association with isDirected=true from E28 to E21 "relaties"
R14. Association with isDirected=true from E28 to E12 "zaken"
R15. Association with isDirected=true from E28 to E26 "rollen"
R16. Association with isDirected=true from E28 to E29 "processtappen"
R17. Association with isDirected=true from E28 to E27 "dossiers"
R18. Association with isDirected=true from E28 to E28 "isDeelprocesVan"
R19. Association with isDirected=true from E28 to E28 "deelprocessen"
R20. Association with isDirected=true from E28 to E13 "informatieobjecten"
R21. Association with isDirected=true from E28 to E19 "zaakobjecten"
R22. Association with isDirected=true from E27 to E21 "relaties"
R23. Association with isDirected=true from E27 to E6 "contactmomenten"
R24. Association with isDirected=true from E27 to E12 "zaken"
R25. Association with isDirected=true from E27 to E27 "omvattendDossier"
R26. Association with isDirected=true from E27 to E27 "deelDossiers"
R27. Association with isDirected=true from E27 to E13 "informatieobjecten"
R28. Association with isDirected=true from E27 to E28 "processen"
R29. Association with isDirected=true from E27 to E19 "zaakobjecten"
R30. Association with isDirected=true from E17 to E20 "zaakrol"
R31. Association with isDirected=true from E17 to E12 "zaak"
R32. Association with isDirected=true from E29 to E26 "rollen"
R33. Association with isDirected=true from E29 to E29 "vorigeProcesstappen"
R34. Association with isDirected=true from E29 to E28 "proces"
R35. Association with isDirected=true from E26 to E21 "relatie"
R36. Association with isDirected=true from E26 to E29 "processtappen"
R37. Association with isDirected=true from E26 to E28 "processen"
R38. Association with isDirected=true from E12 to E21 "relaties"
R39. Association with isDirected=true from E12 to E6 "contactmomenten"
R40. Association with isDirected=true from E12 to E20 "rollen"
R41. Association with isDirected=true from E12 to E12 "gerelateerdeZaken"
R42. Association with isDirected=true from E12 to E12 "isDeelzaakVan"
R43. Association with isDirected=true from E12 to E12 "deelzaken"
R44. Association with isDirected=true from E12 to E27 "dossier"
R45. Association with isDirected=true from E12 to E23 "zaaktype"
R46. Association with isDirected=true from E12 to E17 "zaakstatussen"
R47. Association with isDirected=true from E12 to E13 "informatieobjecten"
R48. Association with isDirected=true from E12 to E28 "processen"
R49. Association with isDirected=true from E12 to E19 "objecten"
R50. Association with isDirected=true from E20 to E22 "afwijkendContactgegegeven"
R51. Association with isDirected=true from E20 to E21 "relatie"
R52. Association with isDirected=true from E20 to E12 "zaken"
R53. Association with isDirected=true from E20 to E17 "zaakstatussen"
R54. Association with isDirected=true from E6 to E27 "dossier"
R55. Association with isDirected=true from E6 to E12 "zaak"
R56. Association with isDirected=true from E6 to E13 "informatieobjecten"
R57. Association with isDirected=true from E21 to E24 "rollen"
R58. Association with isDirected=true from E21 to E25 "AuthentiekeGegevens"
R59. Association with isDirected=true from E25 to E21 "relatie"
