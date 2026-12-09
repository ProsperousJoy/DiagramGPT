Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 38 elemen dan 59 hubungan.
Judul: Projectontwikkeling

Elemen:
E1. Grouping "Informatiedomeinmodel Projectontwikkeling"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Gebouw" (di dalam E1)
E6. Label "Projectontwikkeling" (di dalam E2)
E7. Label "Relaties" (di dalam E2)
E8. Label "Overeenkomsten" (di dalam E2)
E9. Label "Vastgoed" (di dalam E2)
E10. Label "Dossier" (di dalam E2)
E11. DataObject "KadasterPerceel" (di dalam E1)
E12. Label "Onderhoud" (di dalam E2)
E13. Label "Woonruimteverdeling" (di dalam E2)
E14. Label "Energie" (di dalam E2)
E15. DataObject "Beleidswaarde" (di dalam E1)
E16. Label "Kwaliteit" (di dalam E2)
E17. Label "Algemeen" (di dalam E2)
E18. DataObject "Cluster" (di dalam E1)
E19. DataObject "Project" (di dalam E1)
E20. DataObject "Projectdoelstelling" (di dalam E1)
E21. DataObject "Marktwaarde" (di dalam E1)
E22. DataObject "Eenheid" (di dalam E1)
E23. DataObject "Dossier" (di dalam E1)
E24. DataObject "Relatie" (di dalam E1)
E25. DataObject "Projectrol" (di dalam E1)
E26. DataObject "Aanbesteding" (di dalam E1)
E27. DataObject "Relatierol" (di dalam E1)
E28. DataObject "Projectfase" (di dalam E1)
E29. DataObject "Projectfasebesluit" (di dalam E1)
E30. DataObject "Grootboekrekening" (di dalam E1)
E31. DataObject "Projectbudgetregel" (di dalam E1)
E32. DataObject "Projecttaak" (di dalam E1)
E33. DataObject "BtwTarief" (di dalam E1)
E34. DataObject "Overeenkomst" (di dalam E1)
E35. DataObject "Kwaliteitsmetingsverzoek" (di dalam E1)
E36. DataObject "Projectorder" (di dalam E1)
E37. DataObject "Inkoopopdracht" (di dalam E1)
E38. DataObject "Projectbesteding" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E37 ke E36 "projectorders"
R2. Association dengan isDirected=true dari E37 ke E34 "overeenkomst"
R3. Association dengan isDirected=true dari E24 ke E27 "rollen"
R4. Association dengan isDirected=true dari E19 ke E18 "clusters"
R5. Association dengan isDirected=true dari E19 ke E11 "percelen"
R6. Association dengan isDirected=true dari E19 ke E22 "(voorlopig) eenheden"
R7. Association dengan isDirected=true dari E19 ke E23 "dossier"
R8. Association dengan isDirected=true dari E19 ke E25 "rollen"
R9. Association dengan isDirected=true dari E19 ke E26 "aanbestedingen"
R10. Association dengan isDirected=true dari E19 ke E28 "fasen"
R11. Association dengan isDirected=true dari E19 ke E20 "doelstelling"
R12. Association dengan isDirected=true dari E19 ke E19 "bovenliggendProject"
R13. Association dengan isDirected=true dari E28 ke E25 "rollen"
R14. Association dengan isDirected=true dari E28 ke E29 "fasebesluit"
R15. Association dengan isDirected=true dari E28 ke E31 "budgetregels"
R16. Association dengan isDirected=true dari E28 ke E19 "project"
R17. Association dengan isDirected=true dari E28 ke E32 "taken"
R18. Association dengan isDirected=true dari E32 ke E36 "orders"
R19. Association dengan isDirected=true dari E32 ke E35 "kwaliteitsmetingVerzoeken"
R20. Association dengan isDirected=true dari E32 ke E25 "rollen"
R21. Association dengan isDirected=true dari E32 ke E28 "fase"
R22. Association dengan isDirected=true dari E32 ke E38 "bestedingen"
R23. Association dengan isDirected=true dari E32 ke E22 "eenheden"
R24. Association dengan isDirected=true dari E32 ke E11 "kadasterPercelen"
R25. Association dengan isDirected=true dari E32 ke E18 "clusters"
R26. Association dengan isDirected=true dari E31 ke E36 "projectorder"
R27. Association dengan isDirected=true dari E31 ke E28 "fase"
R28. Association dengan isDirected=true dari E31 ke E31 "bovenliggendeBudgetregels"
R29. Association dengan isDirected=true dari E31 ke E29 "fasebesluit"
R30. Association dengan isDirected=true dari E31 ke E33 "btwTarief"
R31. Association dengan isDirected=true dari E31 ke E20 "projectdoelstelling"
R32. Association dengan isDirected=true dari E31 ke E30 "grootboekrekening"
R33. Association dengan isDirected=true dari E26 ke E19 "project"
R34. Association dengan isDirected=true dari E26 ke E34 "overeenkomst"
R35. Association dengan isDirected=true dari E29 ke E28 "fase"
R36. Association dengan isDirected=true dari E29 ke E31 "budgetregels"
R37. Association dengan isDirected=true dari E25 ke E28 "fasen"
R38. Association dengan isDirected=true dari E25 ke E32 "taken"
R39. Association dengan isDirected=true dari E25 ke E24 "relatie"
R40. Association dengan isDirected=true dari E25 ke E19 "projecten"
R41. Association dengan isDirected=true dari E25 ke E22 "eenheid"
R42. Association dengan isDirected=true dari E22 ke E24 "relaties"
R43. Association dengan isDirected=true dari E22 ke E19 "projecten"
R44. Association dengan isDirected=true dari E35 ke E32 "taak"
R45. Association dengan isDirected=true dari E36 ke E32 "taak"
R46. Association dengan isDirected=true dari E36 ke E31 "budgetregels"
R47. Association dengan isDirected=true dari E36 ke E34 "overeenkomst"
R48. Association dengan isDirected=true dari E36 ke E37 "inkoopopdracht"
R49. Association dengan isDirected=true dari E36 ke E38 "bestedingen"
R50. Association dengan isDirected=true dari E5 ke E11 "percelen"
R51. Association dengan isDirected=true dari E38 ke E31 "budgetregel"
R52. Association dengan isDirected=true dari E38 ke E36 "order"
R53. Association dengan isDirected=true dari E38 ke E32 "taak"
R54. Association dengan isDirected=true dari E20 ke E15 "beleidswaarde"
R55. Association dengan isDirected=true dari E20 ke E21 "marktwaarde"
R56. Association dengan isDirected=true dari E20 ke E31 "initiëleBudgetregels"
R57. Association dengan isDirected=true dari E20 ke E19 "project"
R58. Association dengan isDirected=true dari E33 ke E31 "projectbudgetregels"
R59. Association dengan isDirected=true dari E30 ke E31 "projectbudgetregels"
