Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 3 relationships.
Title: 2.2.2.4. Gamification - Conceptual Architecture Mapping

Elements:
E1. BusinessFunction "4. Gamification"
E2. BusinessFunction "4.1. Score" (inside E1)
E3. BusinessFunction "4.2. Scoring rules" (inside E1)
E4. BusinessFunction "4.3. Redemption Rules" (inside E1)
E5. ApplicationComponent "HeyBlue Scoring"
E6. ApplicationComponent "HeyBlue Business Rules"
E7. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Relationships:
R1. Realization from E5 to E2
R2. Realization from E6 to E4
R3. Realization from E6 to E3
