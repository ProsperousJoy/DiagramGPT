Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 59 hubungan.
Judul: Dossier

Elemen:
E1. Grouping "Informatiedomeinmodel Dossier"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. Label "Projectontwikkeling" (di dalam E2)
E6. DataObject "Contactmoment" (di dalam E1)
E7. Label "Relaties" (di dalam E2)
E8. Label "Overeenkomsten" (di dalam E2)
E9. Label "Vastgoed" (di dalam E2)
E10. Label "Dossier" (di dalam E2)
E11. Label "Onderhoud" (di dalam E2)
E12. DataObject "Zaak" (di dalam E1)
E13. DataObject "Informatieobject" (di dalam E1)
E14. Label "Woonruimteverdeling" (di dalam E2)
E15. Label "Energie" (di dalam E2)
E16. Label "Kwaliteit" (di dalam E2)
E17. DataObject "Zaakstatus" (di dalam E1)
E18. Label "Algemeen" (di dalam E2)
E19. DataObject "Zaakobject" (di dalam E1)
E20. DataObject "Zaakrol" (di dalam E1)
E21. DataObject "Relatie" (di dalam E1)
E22. DataObject "Contactgegeven" (di dalam E1)
E23. DataObject "Zaaktype" (di dalam E1)
E24. DataObject "Relatierol" (di dalam E1)
E25. DataObject "AuthentiekGegeven" (di dalam E1)
E26. DataObject "Procesrol" (di dalam E1)
E27. DataObject "Dossier" (di dalam E1)
E28. DataObject "Proces" (di dalam E1)
E29. DataObject "Processtap" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E13 ke E21 "relaties"
R2. Association dengan isDirected=true dari E13 ke E6 "contactmomenten"
R3. Association dengan isDirected=true dari E13 ke E12 "zaken"
R4. Association dengan isDirected=true dari E13 ke E27 "dossiers"
R5. Association dengan isDirected=true dari E13 ke E28 "processen"
R6. Association dengan isDirected=true dari E13 ke E13 "bijlagen"
R7. Association dengan isDirected=true dari E13 ke E13 "isBijlageVan"
R8. Association dengan isDirected=true dari E13 ke E13 "informatieobjecten"
R9. Association dengan isDirected=true dari E13 ke E19 "zaakobjecten"
R10. Association dengan isDirected=true dari E23 ke E21 "relatie"
R11. Association dengan isDirected=true dari E23 ke E12 "zaken"
R12. Association dengan isDirected=true dari E23 ke E17 "zaakstatussen"
R13. Association dengan isDirected=true dari E28 ke E21 "relaties"
R14. Association dengan isDirected=true dari E28 ke E12 "zaken"
R15. Association dengan isDirected=true dari E28 ke E26 "rollen"
R16. Association dengan isDirected=true dari E28 ke E29 "processtappen"
R17. Association dengan isDirected=true dari E28 ke E27 "dossiers"
R18. Association dengan isDirected=true dari E28 ke E28 "isDeelprocesVan"
R19. Association dengan isDirected=true dari E28 ke E28 "deelprocessen"
R20. Association dengan isDirected=true dari E28 ke E13 "informatieobjecten"
R21. Association dengan isDirected=true dari E28 ke E19 "zaakobjecten"
R22. Association dengan isDirected=true dari E27 ke E21 "relaties"
R23. Association dengan isDirected=true dari E27 ke E6 "contactmomenten"
R24. Association dengan isDirected=true dari E27 ke E12 "zaken"
R25. Association dengan isDirected=true dari E27 ke E27 "omvattendDossier"
R26. Association dengan isDirected=true dari E27 ke E27 "deelDossiers"
R27. Association dengan isDirected=true dari E27 ke E13 "informatieobjecten"
R28. Association dengan isDirected=true dari E27 ke E28 "processen"
R29. Association dengan isDirected=true dari E27 ke E19 "zaakobjecten"
R30. Association dengan isDirected=true dari E17 ke E20 "zaakrol"
R31. Association dengan isDirected=true dari E17 ke E12 "zaak"
R32. Association dengan isDirected=true dari E29 ke E26 "rollen"
R33. Association dengan isDirected=true dari E29 ke E29 "vorigeProcesstappen"
R34. Association dengan isDirected=true dari E29 ke E28 "proces"
R35. Association dengan isDirected=true dari E26 ke E21 "relatie"
R36. Association dengan isDirected=true dari E26 ke E29 "processtappen"
R37. Association dengan isDirected=true dari E26 ke E28 "processen"
R38. Association dengan isDirected=true dari E12 ke E21 "relaties"
R39. Association dengan isDirected=true dari E12 ke E6 "contactmomenten"
R40. Association dengan isDirected=true dari E12 ke E20 "rollen"
R41. Association dengan isDirected=true dari E12 ke E12 "gerelateerdeZaken"
R42. Association dengan isDirected=true dari E12 ke E12 "isDeelzaakVan"
R43. Association dengan isDirected=true dari E12 ke E12 "deelzaken"
R44. Association dengan isDirected=true dari E12 ke E27 "dossier"
R45. Association dengan isDirected=true dari E12 ke E23 "zaaktype"
R46. Association dengan isDirected=true dari E12 ke E17 "zaakstatussen"
R47. Association dengan isDirected=true dari E12 ke E13 "informatieobjecten"
R48. Association dengan isDirected=true dari E12 ke E28 "processen"
R49. Association dengan isDirected=true dari E12 ke E19 "objecten"
R50. Association dengan isDirected=true dari E20 ke E22 "afwijkendContactgegegeven"
R51. Association dengan isDirected=true dari E20 ke E21 "relatie"
R52. Association dengan isDirected=true dari E20 ke E12 "zaken"
R53. Association dengan isDirected=true dari E20 ke E17 "zaakstatussen"
R54. Association dengan isDirected=true dari E6 ke E27 "dossier"
R55. Association dengan isDirected=true dari E6 ke E12 "zaak"
R56. Association dengan isDirected=true dari E6 ke E13 "informatieobjecten"
R57. Association dengan isDirected=true dari E21 ke E24 "rollen"
R58. Association dengan isDirected=true dari E21 ke E25 "AuthentiekeGegevens"
R59. Association dengan isDirected=true dari E25 ke E21 "relatie"
