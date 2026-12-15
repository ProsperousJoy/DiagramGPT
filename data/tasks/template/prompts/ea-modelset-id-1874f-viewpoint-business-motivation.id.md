Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 27 hubungan.
Judul: Viewpoint: Business Motivation

Elemen:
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

Hubungan:
R1. Association dari E4 ke E7
R2. Association dari E4 ke E8
R3. Association dari E4 ke E6
R4. Association dari E10 ke E8
R5. Association dari E10 ke E6
R6. Association dari E10 ke E7
R7. Association dari E11 ke E8
R8. Association dari E11 ke E7
R9. Association dari E8 ke E12
R10. Association dari E8 ke E13
R11. Association dari E8 ke E14
R12. Association dari E8 ke E3
R13. Association dari E7 ke E12
R14. Association dari E7 ke E13
R15. Association dari E7 ke E14
R16. Association dari E7 ke E3
R17. Influence dari E15 ke E11
R18. Influence dari E17 ke E13
R19. Influence dari E17 ke E14
R20. Influence dari E16 ke E14
R21. Association dari E18 ke E16
R22. Association dari E18 ke E15
R23. Association dari E18 ke E12
R24. Influence dari E9 ke E4
R25. Influence dari E9 ke E14
R26. Aggregation dari E1 ke E5
R27. Access dengan accessType=Write dari E2 ke E1
