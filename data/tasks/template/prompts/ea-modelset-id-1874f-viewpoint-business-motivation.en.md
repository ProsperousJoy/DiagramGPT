Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 27 relationships.
Title: Viewpoint: Business Motivation

Elements:
E1. DataObject "Email Thread"
E2. ApplicationInterface "Email Client InBox"
E3. Driver "Accountability"
E4. Driver "Guidance"
E5. DataObject "Email Message"
E6. Stakeholder "Seeking Prospect"
E7. Stakeholder "Partner Teammate"
E8. Stakeholder "Kindred Colleague"
E9. Assessment "Email Messages do not Proactively Remind Audience of Tasks"
E10. Driver "Openness"
E11. Driver "Privacy"
E12. Driver "Comprehension"
E13. Driver "Awareness"
E14. Driver "Timeliness"
E15. Assessment "Email Threads include Unwanted Participants"
E16. Assessment "Email Threads are Hijacked by Blackhole Distractors"
E17. Assessment "Email Threads exclude Key Participants"
E18. Stakeholder "Distracting Blackhole"

Relationships:
R1. Association from E4 to E7
R2. Association from E4 to E8
R3. Association from E4 to E6
R4. Association from E10 to E8
R5. Association from E10 to E6
R6. Association from E10 to E7
R7. Association from E11 to E8
R8. Association from E11 to E7
R9. Association from E8 to E12
R10. Association from E8 to E13
R11. Association from E8 to E14
R12. Association from E8 to E3
R13. Association from E7 to E12
R14. Association from E7 to E13
R15. Association from E7 to E14
R16. Association from E7 to E3
R17. Influence from E15 to E11
R18. Influence from E17 to E13
R19. Influence from E17 to E14
R20. Influence from E16 to E14
R21. Association from E18 to E16
R22. Association from E18 to E15
R23. Association from E18 to E12
R24. Influence from E9 to E4
R25. Influence from E9 to E14
R26. Aggregation from E1 to E5
R27. Access with accessType=Write from E2 to E1
