Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 2 relationships.
Title: Onderzoeksresultaten

Elements:
E1. DataObject "KMT: Onderzoeksresultaten"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Onderzoeksresultaat" (inside E1)
E6. Label "Projectontwikkeling" (inside E2)
E7. Label "Relaties" (inside E2)
E8. Label "Overeenkomsten" (inside E2)
E9. Label "Vastgoed" (inside E2)
E10. DataObject "VragenlijstAntwoord" (inside E1)
E11. Label "Dossier" (inside E2)
E12. Label "Onderhoud" (inside E2)
E13. Label "Woonruimteverdeling" (inside E2)
E14. Label "Energie" (inside E2)
E15. DataObject "VragenlijstRegel" (inside E1)
E16. Label "Kwaliteit" (inside E2)
E17. Label "Algemeen" (inside E2)

Relationships:
R1. Association with isDirected=true from E10 to E15 "vraag"
R2. Association with isDirected=true from E5 to E10 "antwoorden"
