Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 25 relationships.
Title: LDT http services

Elements:
E1. Label "robots.txt changelog.txt favicon.ico /config/* /images/* /js/* /css/* /fonts/*"
E2. ApplicationService "Static content"
E3. ApplicationService "GUI services"
E4. ApplicationService "[print-graph] (svg2pdf and svg2png)"
E5. ApplicationService "Authentication"
E6. Label "login login-error exit"
E7. ApplicationService "[resource]"
E8. ApplicationService "Basic LD providing"
E9. ApplicationService "[sparql] endpoint"
E10. ApplicationService "[query] (REST services)"
E11. ApplicationService "URI dereferencing"
E12. Label "id -> doc def context"
E13. ApplicationService "http endpoint"
E14. ApplicationService "LD Creation"
E15. ApplicationService "Update (LD production)"
E16. ApplicationService "Container (uploads)"
E17. ApplicationService "LDT Management"
E18. ApplicationService "[backstage]"
E19. ApplicationService "Monitoring"
E20. Label "info header version"
E21. ApplicationService "[textsearch]"
E22. ApplicationService "Url (federated sparql)"
E23. ApplicationService "[resourcex] plain LD"
E24. ApplicationService "LDT Specific"
E25. ApplicationService "[document]"
E26. ApplicationService "Git (fetch data from git)"
E27. ApplicationService "Edit (upload data to git)"

Relationships:
R1. Specialization from E2 to E3
R2. Line from E1 to E2
R3. Specialization from E5 to E3
R4. Line from E6 to E5
R5. Specialization from E9 to E8
R6. Specialization from E18 to E17
R7. Specialization from E4 to E3
R8. Specialization from E10 to E8
R9. Specialization from E26 to E24
R10. Specialization from E22 to E24
R11. Specialization from E16 to E14
R12. Specialization from E15 to E14
R13. Specialization from E11 to E8
R14. Specialization from E7 to E8
R15. Specialization from E27 to E24
R16. Specialization from E3 to E13
R17. Specialization from E8 to E13
R18. Line from E12 to E11
R19. Specialization from E23 to E24
R20. Specialization from E25 to E24
R21. Specialization from E19 to E17
R22. Line from E20 to E19
R23. Specialization from E17 to E13
R24. Specialization from E24 to E13
R25. Specialization from E14 to E13
