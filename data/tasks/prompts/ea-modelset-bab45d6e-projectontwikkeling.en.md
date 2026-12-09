Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 38 elements and 59 relationships.
Title: Projectontwikkeling

Elements:
E1. Grouping "Informatiedomeinmodel Projectontwikkeling"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Gebouw" (inside E1)
E6. Label "Projectontwikkeling" (inside E2)
E7. Label "Relaties" (inside E2)
E8. Label "Overeenkomsten" (inside E2)
E9. Label "Vastgoed" (inside E2)
E10. Label "Dossier" (inside E2)
E11. DataObject "KadasterPerceel" (inside E1)
E12. Label "Onderhoud" (inside E2)
E13. Label "Woonruimteverdeling" (inside E2)
E14. Label "Energie" (inside E2)
E15. DataObject "Beleidswaarde" (inside E1)
E16. Label "Kwaliteit" (inside E2)
E17. Label "Algemeen" (inside E2)
E18. DataObject "Cluster" (inside E1)
E19. DataObject "Project" (inside E1)
E20. DataObject "Projectdoelstelling" (inside E1)
E21. DataObject "Marktwaarde" (inside E1)
E22. DataObject "Eenheid" (inside E1)
E23. DataObject "Dossier" (inside E1)
E24. DataObject "Relatie" (inside E1)
E25. DataObject "Projectrol" (inside E1)
E26. DataObject "Aanbesteding" (inside E1)
E27. DataObject "Relatierol" (inside E1)
E28. DataObject "Projectfase" (inside E1)
E29. DataObject "Projectfasebesluit" (inside E1)
E30. DataObject "Grootboekrekening" (inside E1)
E31. DataObject "Projectbudgetregel" (inside E1)
E32. DataObject "Projecttaak" (inside E1)
E33. DataObject "BtwTarief" (inside E1)
E34. DataObject "Overeenkomst" (inside E1)
E35. DataObject "Kwaliteitsmetingsverzoek" (inside E1)
E36. DataObject "Projectorder" (inside E1)
E37. DataObject "Inkoopopdracht" (inside E1)
E38. DataObject "Projectbesteding" (inside E1)

Relationships:
R1. Association with isDirected=true from E37 to E36 "projectorders"
R2. Association with isDirected=true from E37 to E34 "overeenkomst"
R3. Association with isDirected=true from E24 to E27 "rollen"
R4. Association with isDirected=true from E19 to E18 "clusters"
R5. Association with isDirected=true from E19 to E11 "percelen"
R6. Association with isDirected=true from E19 to E22 "(voorlopig) eenheden"
R7. Association with isDirected=true from E19 to E23 "dossier"
R8. Association with isDirected=true from E19 to E25 "rollen"
R9. Association with isDirected=true from E19 to E26 "aanbestedingen"
R10. Association with isDirected=true from E19 to E28 "fasen"
R11. Association with isDirected=true from E19 to E20 "doelstelling"
R12. Association with isDirected=true from E19 to E19 "bovenliggendProject"
R13. Association with isDirected=true from E28 to E25 "rollen"
R14. Association with isDirected=true from E28 to E29 "fasebesluit"
R15. Association with isDirected=true from E28 to E31 "budgetregels"
R16. Association with isDirected=true from E28 to E19 "project"
R17. Association with isDirected=true from E28 to E32 "taken"
R18. Association with isDirected=true from E32 to E36 "orders"
R19. Association with isDirected=true from E32 to E35 "kwaliteitsmetingVerzoeken"
R20. Association with isDirected=true from E32 to E25 "rollen"
R21. Association with isDirected=true from E32 to E28 "fase"
R22. Association with isDirected=true from E32 to E38 "bestedingen"
R23. Association with isDirected=true from E32 to E22 "eenheden"
R24. Association with isDirected=true from E32 to E11 "kadasterPercelen"
R25. Association with isDirected=true from E32 to E18 "clusters"
R26. Association with isDirected=true from E31 to E36 "projectorder"
R27. Association with isDirected=true from E31 to E28 "fase"
R28. Association with isDirected=true from E31 to E31 "bovenliggendeBudgetregels"
R29. Association with isDirected=true from E31 to E29 "fasebesluit"
R30. Association with isDirected=true from E31 to E33 "btwTarief"
R31. Association with isDirected=true from E31 to E20 "projectdoelstelling"
R32. Association with isDirected=true from E31 to E30 "grootboekrekening"
R33. Association with isDirected=true from E26 to E19 "project"
R34. Association with isDirected=true from E26 to E34 "overeenkomst"
R35. Association with isDirected=true from E29 to E28 "fase"
R36. Association with isDirected=true from E29 to E31 "budgetregels"
R37. Association with isDirected=true from E25 to E28 "fasen"
R38. Association with isDirected=true from E25 to E32 "taken"
R39. Association with isDirected=true from E25 to E24 "relatie"
R40. Association with isDirected=true from E25 to E19 "projecten"
R41. Association with isDirected=true from E25 to E22 "eenheid"
R42. Association with isDirected=true from E22 to E24 "relaties"
R43. Association with isDirected=true from E22 to E19 "projecten"
R44. Association with isDirected=true from E35 to E32 "taak"
R45. Association with isDirected=true from E36 to E32 "taak"
R46. Association with isDirected=true from E36 to E31 "budgetregels"
R47. Association with isDirected=true from E36 to E34 "overeenkomst"
R48. Association with isDirected=true from E36 to E37 "inkoopopdracht"
R49. Association with isDirected=true from E36 to E38 "bestedingen"
R50. Association with isDirected=true from E5 to E11 "percelen"
R51. Association with isDirected=true from E38 to E31 "budgetregel"
R52. Association with isDirected=true from E38 to E36 "order"
R53. Association with isDirected=true from E38 to E32 "taak"
R54. Association with isDirected=true from E20 to E15 "beleidswaarde"
R55. Association with isDirected=true from E20 to E21 "marktwaarde"
R56. Association with isDirected=true from E20 to E31 "initiëleBudgetregels"
R57. Association with isDirected=true from E20 to E19 "project"
R58. Association with isDirected=true from E33 to E31 "projectbudgetregels"
R59. Association with isDirected=true from E30 to E31 "projectbudgetregels"
