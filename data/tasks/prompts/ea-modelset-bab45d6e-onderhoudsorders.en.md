Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 18 relationships.
Title: Onderhoudsorders

Elements:
E1. DataObject "OHD: Onderhoudsorders"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Defect" (inside E1)
E6. DataObject "Onderhoudsorder" (inside E1)
E7. DataObject "Afspraak" (inside E1)
E8. DataObject "Adres" (inside E1)
E9. Label "Projectontwikkeling" (inside E2)
E10. Label "Relaties" (inside E2)
E11. Label "Overeenkomsten" (inside E2)
E12. Label "Vastgoed" (inside E2)
E13. Label "Dossier" (inside E2)
E14. DataObject "Relatierol" (inside E1)
E15. DataObject "Relatie" (inside E1)
E16. DataObject "Eenheidadres" (inside E1)
E17. Label "Onderhoud" (inside E2)
E18. Label "Woonruimteverdeling" (inside E2)
E19. Label "Energie" (inside E2)
E20. Label "Kwaliteit" (inside E2)
E21. DataObject "Contactgegeven" (inside E1)
E22. DataObject "NatuurlijkPersoon" (inside E1)
E23. DataObject "Onderhoudstaak" (inside E1)
E24. DataObject "Onderhoudstaakvoorcalculatie" (inside E1)
E25. DataObject "Woonplaats" (inside E1)
E26. Label "Algemeen" (inside E2)
E27. DataObject "Telefoonnummer" (inside E1)
E28. DataObject "Onderhoudsbesteding" (inside E1)
E29. DataObject "Standaardprijs" (inside E1)

Relationships:
R1. Association with isDirected=true from E6 to E5 "defecten"
R2. Association with isDirected=true from E6 to E23 "onderhoudstaken"
R3. Association with isDirected=true from E6 to E7 "afspraken"
R4. Association with isDirected=true from E6 to E15 "relaties"
R5. Association with isDirected=true from E5 to E15 "relaties"
R6. Association with isDirected=true from E15 to E21 "contactgegevens"
R7. Association with isDirected=true from E15 to E14 "rollen"
R8. Association with isDirected=true from E23 to E24 "voorcalculaties"
R9. Association with isDirected=true from E23 to E7 "afspraken"
R10. Association with isDirected=true from E23 to E15 "relaties"
R11. Association with isDirected=true from E23 to E28 "onderhoudsbestedingen"
R12. Association with isDirected=true from E24 to E29 "Standaardprijs"
R13. Association with isDirected=true from E7 to E8 "adres"
R14. Association with isDirected=true from E7 to E15 "relaties"
R15. Specialization from E22 to E15
R16. Specialization from E27 to E21
R17. Specialization from E16 to E8
R18. Association with isDirected=true from E16 to E25 "woonplaats"
