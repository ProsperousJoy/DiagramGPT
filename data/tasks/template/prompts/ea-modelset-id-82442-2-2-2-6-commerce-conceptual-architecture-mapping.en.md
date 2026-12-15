Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 4 relationships.
Title: 2.2.2.6. Commerce - Conceptual Architecture Mapping

Elements:
E1. BusinessFunction "6. Commerce"
E2. ApplicationComponent "HeyBlue Content Manager"
E3. BusinessFunction "6.1. Marketplace" (inside E1)
E4. ApplicationComponent "HeyBlue Store Service"
E5. ApplicationComponent "HeyBlue Catalog Service"
E6. BusinessFunction "6.2. Product" (inside E1)
E7. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Relationships:
R1. Realization from E5 to E6
R2. Realization from E2 to E3
R3. Realization from E2 to E6
R4. Realization from E4 to E3
