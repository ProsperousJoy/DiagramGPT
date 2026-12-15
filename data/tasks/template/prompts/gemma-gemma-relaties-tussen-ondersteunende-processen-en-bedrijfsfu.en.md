Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 72 elements and 12 relationships.
Title: Relaties tussen Ondersteunende processen en bedrijfsfuncties

Elements:
E1. BusinessFunction "Informatie- en archiefbeheer"
E2. BusinessFunction "Automatiseringsmanagement"
E3. BusinessFunction "Financieel management"
E4. BusinessFunction "Informatiseringsmanagement"
E5. BusinessFunction "Facturering" (inside E3)
E6. BusinessFunction "Grootboekbeheer" (inside E3)
E7. BusinessFunction "Crediteurenbeheer" (inside E3)
E8. BusinessFunction "Identiteitenbeheer" (inside E2)
E9. BusinessFunction "Architectuur management" (inside E4)
E10. BusinessFunction "Betalingbeheer" (inside E3)
E11. BusinessFunction "Begrotingbeheer" (inside E3)
E12. BusinessFunction "Applicatie-ontwikkeling" (inside E2)
E13. BusinessFunction "Systeembeheer" (inside E2)
E14. BusinessFunction "Kennismanagement" (inside E4)
E15. BusinessFunction "Activabeheer" (inside E3)
E16. BusinessFunction "Vermogensbeheer" (inside E3)
E17. BusinessFunction "Debiteurenbeheer" (inside E3)
E18. BusinessFunction "Functioneel beheer" (inside E2)
E19. BusinessFunction "Applicatiebeheer" (inside E2)
E20. BusinessProcess "Beheren en ontwikkelen"
E21. BusinessProcess "Beheren archief en informatie" (inside E20)
E22. BusinessProcess "Beheren automatisering" (inside E20)
E23. BusinessProcess "Beheren informatiseringsbehoefte" (inside E20)
E24. BusinessProcess "Beheren financiën" (inside E20)
E25. BusinessProcess "Beheren personeel" (inside E20)
E26. BusinessProcess "Beheren veiligheid" (inside E20)
E27. BusinessProcess "Beheren huisvesting" (inside E20)
E28. BusinessFunction "Personeelsmanagement"
E29. BusinessFunction "Veiligheidsmanagement"
E30. BusinessFunction "Huisvesting"
E31. BusinessFunction "Werving en selectie" (inside E28)
E32. BusinessFunction "Medewerkerontwikkeling" (inside E28)
E33. BusinessFunction "Medewerkeradministratie" (inside E28)
E34. BusinessFunction "Beveiliging- en privacymanagement" (inside E29)
E35. BusinessFunction "Cateringbeheer" (inside E30)
E36. BusinessFunction "Intern afvalbeheer" (inside E30)
E37. BusinessFunction "Formatieplanning" (inside E28)
E38. BusinessFunction "Medewerkerbeoordeling" (inside E28)
E39. BusinessFunction "Tijdregistratie" (inside E28)
E40. BusinessFunction "Gebouwen- en ruimtenbeveiliging" (inside E29)
E41. BusinessFunction "Vastgoedbeheer" (inside E30)
E42. BusinessFunction "Goederenafhandeling" (inside E30)
E43. BusinessFunction "Ziekte- en verlofadministratie" (inside E28)
E44. BusinessFunction "Salaris- en declaratieverwerking" (inside E28)
E45. BusinessFunction "Schoonmaak" (inside E30)
E46. BusinessFunction "Bedrijfshulpverlening" (inside E30)
E47. BusinessFunction "Projectmanagement"
E48. BusinessFunction "Projectbeheer" (inside E47)
E49. BusinessFunction "Programmabeheer" (inside E47)
E50. BusinessFunction "Communicatiemanagement"
E51. BusinessFunction "Imago-ontwikkeling" (inside E50)
E52. BusinessFunction "Interne communicatie" (inside E50)
E53. BusinessFunction "Externe communicatie" (inside E50)
E54. BusinessFunction "Projectportfoliobeheer" (inside E47)
E55. BusinessProcess "Uitvoeren ondersteunende processen"
E56. BusinessProcess "Ondersteunen administratief" (inside E55)
E57. BusinessProcess "Uitvoeren communicatie" (inside E55)
E58. BusinessProcess "Uitvoeren juridische ondersteuning" (inside E55)
E59. BusinessProcess "Uitvoeren projectmanagement" (inside E55)
E60. BusinessProcess "Uitvoeren inkoop en contractmanagement" (inside E55)
E61. BusinessFunction "Administratieve ondersteuning"
E62. BusinessFunction "Juridische ondersteuning"
E63. BusinessFunction "Inkoop- en contractmanagement"
E64. BusinessFunction "Middeleninzet planning" (inside E61)
E65. BusinessFunction "Klachtenafhandeling" (inside E62)
E66. BusinessFunction "Compliancebeheer" (inside E62)
E67. BusinessFunction "Juridische advisering" (inside E62)
E68. BusinessFunction "Contractbeheer" (inside E63)
E69. BusinessFunction "Kantoorwerkzaamheden-ondersteuning" (inside E61)
E70. BusinessFunction "Leveranciersbeheer" (inside E63)
E71. BusinessFunction "Aanbesteding" (inside E63)
E72. BusinessFunction "Bestelling" (inside E63)

Relationships:
R1. Serving from E56 to E61
R2. Serving from E57 to E50
R3. Serving from E58 to E62
R4. Serving from E59 to E47
R5. Serving from E60 to E63
R6. Serving from E1 to E21
R7. Serving from E2 to E22
R8. Serving from E3 to E24
R9. Serving from E4 to E23
R10. Serving from E28 to E25
R11. Serving from E29 to E26
R12. Serving from E30 to E27
