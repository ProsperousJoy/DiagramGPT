Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 11 relationships.
Title: 2.2.2.5. Foundation - Conceptual Architecture Mapping

Elements:
E1. ApplicationComponent "API Gateway"
E2. ApplicationComponent "HeyBlue Mobile"
E3. ApplicationComponent "HeyBlue Web"
E4. ApplicationComponent "HeyBlue Content Manager"
E5. ApplicationComponent "Analytics"
E6. BusinessFunction "5. Foundation"
E7. BusinessFunction "5.1. APIs" (inside E6)
E8. BusinessFunction "5.2. Widgets" (inside E6)
E9. BusinessFunction "5.3. Analytics" (inside E6)
E10. ApplicationComponent "HeyBlue Archive"
E11. BusinessFunction "5.4. Notifications" (inside E6)
E12. BusinessFunction "5.5. Authentication & Authorization" (inside E6)
E13. BusinessFunction "5.6. Content" (inside E6)
E14. BusinessFunction "5.7. Privacy and Security" (inside E6)
E15. ApplicationComponent "HeyBlue Tracking & Notification"
E16. ApplicationComponent "Identity Manager"
E17. ApplicationComponent "Mail Validator"
E18. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Relationships:
R1. Realization from E1 to E7
R2. Realization from E2 to E8
R3. Realization from E3 to E8
R4. Realization from E4 to E8
R5. Realization from E4 to E13
R6. Realization from E5 to E9
R7. Realization from E10 to E9
R8. Realization from E16 to E12
R9. Realization from E16 to E14
R10. Realization from E17 to E14
R11. Realization from E15 to E11
