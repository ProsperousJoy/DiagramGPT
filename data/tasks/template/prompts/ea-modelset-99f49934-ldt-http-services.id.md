Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 25 hubungan.
Judul: LDT http services

Elemen:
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

Hubungan:
R1. Specialization dari E2 ke E3
R2. Line dari E1 ke E2
R3. Specialization dari E5 ke E3
R4. Line dari E6 ke E5
R5. Specialization dari E9 ke E8
R6. Specialization dari E18 ke E17
R7. Specialization dari E4 ke E3
R8. Specialization dari E10 ke E8
R9. Specialization dari E26 ke E24
R10. Specialization dari E22 ke E24
R11. Specialization dari E16 ke E14
R12. Specialization dari E15 ke E14
R13. Specialization dari E11 ke E8
R14. Specialization dari E7 ke E8
R15. Specialization dari E27 ke E24
R16. Specialization dari E3 ke E13
R17. Specialization dari E8 ke E13
R18. Line dari E12 ke E11
R19. Specialization dari E23 ke E24
R20. Specialization dari E25 ke E24
R21. Specialization dari E19 ke E17
R22. Line dari E20 ke E19
R23. Specialization dari E17 ke E13
R24. Specialization dari E24 ke E13
R25. Specialization dari E14 ke E13
