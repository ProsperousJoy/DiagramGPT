Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 11 relationships.
Title: 2.2.2.7. Enterprise - Conceptual Architecture Mapping

Elements:
E1. ApplicationComponent "Finance / Treasury"
E2. ApplicationComponent "Zoho"
E3. BusinessFunction "7. Enterprise"
E4. BusinessFunction "7.1. Investments" (inside E3)
E5. BusinessFunction "7.2. Human Resources" (inside E3)
E6. BusinessFunction "7.3. Regulatory Compliance" (inside E3)
E7. BusinessFunction "7.4. Information Management" (inside E3)
E8. BusinessFunction "7.5. Finance & Treasury" (inside E3)
E9. BusinessFunction "7.6. Integration Management" (inside E3)
E10. BusinessFunction "7.7. Enterprise Wide IT" (inside E3)
E11. BusinessFunction "7.8. Risk & Fraud Management" (inside E3)
E12. ApplicationComponent "CI/CD engine"
E13. ApplicationComponent "Mailing"
E14. ApplicationComponent "Code repository"
E15. ApplicationComponent "Gsuite"
E16. ApplicationComponent "Analytics"
E17. ApplicationComponent "HeyBlue Archive"
E18. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Relationships:
R1. Realization from E16 to E7
R2. Realization from E16 to E11
R3. Realization from E17 to E7
R4. Realization from E1 to E4
R5. Realization from E1 to E8
R6. Realization from E13 to E10
R7. Realization from E14 to E10
R8. Realization from E12 to E10
R9. Realization from E15 to E11
R10. Realization from E15 to E6
R11. Realization from E2 to E5
