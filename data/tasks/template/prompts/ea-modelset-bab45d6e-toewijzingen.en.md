Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 12 relationships.
Title: Toewijzingen

Elements:
E1. DataObject "WRV: Toewijzingen"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Overeenkomst" (inside E1)
E5. DataObject "Toewijzing" (inside E1)
E6. DataObject "Voorrangsregeling" (inside E1)
E7. Label "Financiën" (inside E2)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. DataObject "Kandidaat" (inside E1)
E11. Label "Overeenkomsten" (inside E2)
E12. DataObject "VoorrangsregelingProfiel" (inside E1)
E13. Label "Vastgoed" (inside E2)
E14. Label "Dossier" (inside E2)
E15. Label "Onderhoud" (inside E2)
E16. DataObject "Relatierol" (inside E1)
E17. DataObject "Relatie" (inside E1)
E18. Label "Woonruimteverdeling" (inside E2)
E19. Label "Energie" (inside E2)
E20. Label "Kwaliteit" (inside E2)
E21. Label "Algemeen" (inside E2)
E22. DataObject "Relatiegroep" (inside E1)
E23. DataObject "NatuurlijkPersoon" (inside E1)
E24. DataObject "Inkomen" (inside E1)
E25. DataObject "Opleiding" (inside E1)
E26. DataObject "Signalering" (inside E1)

Relationships:
R1. Association with isDirected=true from E5 to E4 "overeenkomst"
R2. Association with isDirected=true from E5 to E6 "voorrangsregelingen"
R3. Association with isDirected=true from E5 to E10 "kandidaat"
R4. Association with isDirected=true from E6 to E12 "profiel"
R5. Association with isDirected=true from E10 to E17 "relatie"
R6. Association with isDirected=true from E23 to E24 "inkomens"
R7. Association with isDirected=true from E23 to E25 "opleidingen"
R8. Association with isDirected=true from E23 to E26 "signaleringen"
R9. Specialization from E23 to E17
R10. Association with isDirected=true from E17 to E16 "rollen"
R11. Specialization from E22 to E17
R12. Association with isDirected=true from E22 to E17 "relaties"
