Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 17 relationships.
Title: Onderhoudsverzoeken

Elements:
E1. DataObject "OHD: Onderhoudsverzoeken"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Onderhoudsverzoek" (inside E1)
E5. DataObject "Relatie" (inside E1)
E6. Label "Financiën" (inside E2)
E7. DataObject "NatuurlijkPersoon" (inside E1)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. Label "Vastgoed" (inside E2)
E12. DataObject "Relatierol" (inside E1)
E13. Label "Dossier" (inside E2)
E14. Label "Onderhoud" (inside E2)
E15. Label "Woonruimteverdeling" (inside E2)
E16. DataObject "Onderhoudstaak" (inside E1)
E17. DataObject "Afspraak" (inside E1)
E18. DataObject "Defect" (inside E1)
E19. DataObject "Contactmoment" (inside E1)
E20. DataObject "Contactgegeven" (inside E1)
E21. Label "Energie" (inside E2)
E22. Label "Kwaliteit" (inside E2)
E23. Label "Algemeen" (inside E2)
E24. DataObject "Telefoonnummer" (inside E1)
E25. DataObject "Onderhoudsbesteding" (inside E1)
E26. DataObject "Onderhoudstaakvoorcalculatie" (inside E1)
E27. DataObject "Standaardprijs" (inside E1)

Relationships:
R1. Association with isDirected=true from E4 to E18 "defecten"
R2. Association with isDirected=true from E4 to E19 "contactmomenten"
R3. Association with isDirected=true from E4 to E17 "voorkeursafspraken"
R4. Association with isDirected=true from E4 to E5 "relaties"
R5. Association with isDirected=true from E4 to E16 "onderhoudstaken"
R6. Association with isDirected=true from E18 to E5 "relaties"
R7. Association with isDirected=true from E17 to E5 "relaties"
R8. Association with isDirected=true from E5 to E20 "contactgegevens"
R9. Association with isDirected=true from E5 to E12 "rollen"
R10. Association with isDirected=true from E16 to E5 "relaties"
R11. Association with isDirected=true from E16 to E25 "onderhoudsbestedingen"
R12. Association with isDirected=true from E16 to E17 "afspraken"
R13. Association with isDirected=true from E16 to E26 "voorcalculaties"
R14. Association with isDirected=true from E26 to E27 "Standaardprijs"
R15. Specialization from E24 to E20
R16. Association with isDirected=true from E19 to E5 "relaties"
R17. Specialization from E7 to E5
