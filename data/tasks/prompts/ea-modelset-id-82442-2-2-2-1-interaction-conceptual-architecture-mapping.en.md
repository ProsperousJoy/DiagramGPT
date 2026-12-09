Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 24 relationships.
Title: 2.2.2.1. Interaction - Conceptual Architecture Mapping

Elements:
E1. ApplicationComponent "HeyBlue Social Media"
E2. ApplicationComponent "HeyBlue BFF Mobile"
E3. ApplicationComponent "HeyBlue BFF Web"
E4. ApplicationComponent "HeyBlue User Service"
E5. BusinessFunction "1. Interaction"
E6. BusinessFunction "1.1. Sharing" (inside E5)
E7. BusinessFunction "1.2. Messaging" (inside E5)
E8. BusinessFunction "1.3. Collaboration" (inside E5)
E9. BusinessFunction "1.4. Connection" (inside E5)
E10. ApplicationComponent "HeyBlue Mobile"
E11. ApplicationComponent "HeyBlue Web"
E12. ApplicationComponent "HeyBlue Tracking & Notification"
E13. ApplicationComponent "HeyBlue Business Rules"
E14. Label "For the represented domain, this view describes how each reference business function is covered by a conceptual application"

Relationships:
R1. Realization from E12 to E9
R2. Realization from E12 to E7
R3. Realization from E10 to E7
R4. Realization from E10 to E6
R5. Realization from E10 to E8
R6. Realization from E10 to E9
R7. Realization from E11 to E6
R8. Realization from E11 to E7
R9. Realization from E11 to E8
R10. Realization from E11 to E9
R11. Realization from E2 to E6
R12. Realization from E2 to E8
R13. Realization from E2 to E9
R14. Realization from E3 to E6
R15. Realization from E3 to E7
R16. Realization from E3 to E8
R17. Realization from E3 to E9
R18. Realization from E1 to E6
R19. Realization from E1 to E8
R20. Realization from E13 to E9
R21. Realization from E13 to E8
R22. Realization from E13 to E7
R23. Realization from E13 to E6
R24. Realization from E4 to E9
