Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 9 relationships.
Title: 03. Aplikační vrstva

Elements:
E1. ApplicationService "Zapisování provozních záznamů"
E2. ApplicationService "Zapisování servisních záznamů"
E3. ApplicationService "Vyhledávání záznamů"
E4. ApplicationComponent "IoT klient"
E5. ApplicationComponent "Běžný klient"
E6. ApplicationFunction "Zapsání provozního záznamu" (inside E4)
E7. ApplicationFunction "Zapsání servisního záznamu" (inside E5)
E8. ApplicationFunction "Vyhledání záznamu" (inside E5)
E9. ApplicationInterface "API rozhraní"
E10. DataObject "Databáze záznamů"
E11. DataObject "Provozní záznam"
E12. DataObject "Servisní záznam"

Relationships:
R1. Aggregation from E10 to E12
R2. Aggregation from E10 to E11
R3. Access with accessType=Write from E4 to E10
R4. Composition from E4 to E9
R5. Realization from E6 to E1
R6. Access with accessType=Write from E5 to E10
R7. Composition from E5 to E9
R8. Realization from E8 to E3
R9. Realization from E7 to E2
