Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 36 elements and 53 relationships.
Title: Financien

Elements:
E1. Grouping "Financien"
E2. BusinessObject "Werkorder" (inside E1)
E3. BusinessObject "Applicatie"
E4. BusinessObject "Batch" (inside E1)
E5. BusinessObject "Batchregel" (inside E1)
E6. BusinessObject "Activa" (inside E1)
E7. BusinessObject "Product" (inside E1)
E8. BusinessObject "Opdrachtgever" (inside E1)
E9. BusinessObject "Doelstelling" (inside E1)
E10. BusinessObject "Bankafschrift" (inside E1)
E11. BusinessObject "Begrotingregel" (inside E1)
E12. BusinessObject "Opdrachtnemer" (inside E1)
E13. BusinessObject "Hoofdrekening" (inside E1)
E14. BusinessObject "Mutatie" (inside E1)
E15. BusinessObject "Begroting" (inside E1)
E16. BusinessObject "Kostenplaats" (inside E1)
E17. BusinessObject "Hoofdstuk" (inside E1)
E18. BusinessObject "Rechtspersoon"
E19. BusinessObject "Debiteur" (inside E1)
E20. BusinessObject "Factuur" (inside E1)
E21. BusinessObject "Bankrekening" (inside E1)
E22. BusinessObject "Inkooporder" (inside E1)
E23. BusinessObject "Betaling"
E24. BusinessObject "Subsidie"
E25. BusinessObject "Periode"
E26. BusinessObject "Vastgoedobject"
E27. BusinessObject "Functie"
E28. BusinessObject "Zakelijk Recht"
E29. BusinessObject "Aanvraag Inkooporder"
E30. BusinessObject "Leverancier"
E31. BusinessObject "OrganisatorischeEenheid"
E32. BusinessObject "Werkbon"
E33. BusinessObject "Project"
E34. BusinessObject "Contract"
E35. BusinessObject "Programma"
E36. BusinessObject "Verplichting WMO Jeugd"

Relationships:
R1. Association with isDirected=true from E13 to E2 "heeft"
R2. Association with isDirected=true from E13 to E6 "heeft"
R3. Association with isDirected=true from E13 to E16 "heeft"
R4. Association with isDirected=true from E13 to E13 "valt binnen"
R5. Association with isDirected=true from E16 to E12 "is budgetverantwoordelijk"
R6. Association with isDirected=true from E16 to E22 "heeft"
R7. Association with isDirected=true from E16 to E2 "heeft"
R8. Association with isDirected=true from E16 to E26 "heeft"
R9. Association with isDirected=true from E8 to E7 "is opdrachtgever"
R10. Association with isDirected=true from E8 to E27 "uitgevoerd door"
R11. Association with isDirected=true from E7 to E16 "heeft"
R12. Association with isDirected=true from E9 to E7 "heeft"
R13. Association with isDirected=true from E9 to E8 "is opdrachtgever"
R14. Association with isDirected=true from E4 to E5 "heeft"
R15. Association with isDirected=true from E5 to E14 "leidt tot"
R16. Association with isDirected=true from E14 to E13 "van"
R17. Association with isDirected=true from E14 to E16 "heeft betrekking op"
R18. Association with isDirected=true from E14 to E13 "naar"
R19. Association with isDirected=true from E12 to E27 "uitgevoerd door"
R20. Association with isDirected=true from E12 to E7 "is opdrachtnemer"
R21. Association with isDirected=true from E19 to E20 "heeft"
R22. Specialization from E19 to E18
R23. Association with isDirected=true from E20 to E14 "leidt tot"
R24. Association with isDirected=true from E20 to E30 "crediteur"
R25. Association with isDirected=true from E20 to E16 "schrijft op"
R26. Association with isDirected=true from E20 to E22 "gedekt via"
R27. Association with isDirected=true from E10 to E14 "leidt tot"
R28. Association with isDirected=true from E21 to E23 "van"
R29. Association with isDirected=true from E21 to E10 "heeft"
R30. Association with isDirected=true from E21 to E23 "naar"
R31. Association with isDirected=true from E11 to E17 "betreft"
R32. Association with isDirected=true from E11 to E9 "betreft"
R33. Association with isDirected=true from E11 to E13 "betreft"
R34. Association with isDirected=true from E11 to E16 "betreft"
R35. Association with isDirected=true from E11 to E7 "betreft"
R36. Association with isDirected=true from E17 to E9 "heeft"
R37. Association with isDirected=true from E17 to E25 "binnen"
R38. Association with isDirected=true from E15 to E25 "valt binnen"
R39. Association with isDirected=true from E15 to E11 "heeft"
R40. Association with isDirected=true from E22 to E34 "betreft"
R41. Association with isDirected=true from E22 to E22 "oorspronkelijk"
R42. Association with isDirected=true from E22 to E30 "verplichting aan"
R43. Association with isDirected=true from E22 to E32 "hoort bij"
R44. Association with isDirected=true from E22 to E22 "gerelateerd"
R45. Association with isDirected=true from E22 to E13 "wordt geschreven op"
R46. Association with isDirected=true from E3 to E4 "heeft herkomst"
R47. Association with isDirected=true from E24 to E16 "heeft"
R48. Association with isDirected=true from E28 to E16 "heeft"
R49. Association with isDirected=true from E31 to E16 "heeft"
R50. Association with isDirected=true from E33 to E16 "heeft"
R51. Association with isDirected=true from E35 to E16 "heeft"
R52. Specialization from E36 to E22
R53. Association with isDirected=true from E29 to E22 "mondt uit in"
