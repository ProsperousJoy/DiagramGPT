Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 18 relationships.
Title: Deployment Diagram

Elements:
E1. ApplicationComponent "Web Server"
E2. ApplicationComponent "Database"
E3. Node "Synology NAS TS-218"
E4. SystemSoftware "Docker" (inside E3)
E5. CommunicationNetwork "dms_net (network)" (inside E4)
E6. BusinessActor "User"
E7. Device "Computer"
E8. SystemSoftware "WebBrowser" (inside E7)
E9. SystemSoftware "NGINX 1.17 (on Alpine)" (inside E5)
E10. SystemSoftware "MySQL 8.0 (on Debian Linux 10)" (inside E5)
E11. SystemSoftware "OCRmyPDF 9.7 (on Debian Linux 10)" (inside E5)
E12. SystemSoftware "PHP 7.3 FPM (on Alpine)" (inside E5)
E13. TechnologyInterface "/logs" (inside E11)
E14. TechnologyFunction "OCRmyPDF" (inside E11)
E15. SystemSoftware "Laravel 7.4.0" (inside E12)
E16. Device "Brother MFC - J4625DW (Scanner)"
E17. SystemSoftware "DMS Light 1.0 (webapp)" (inside E15)
E18. TechnologyProcess "watcher" (inside E11)
E19. TechnologyInterface "/inbox" (inside E11)
E20. TechnologyInterface "/err" (inside E11)
E21. TechnologyInterface "/storage" (inside E12)
E22. TechnologyFunction "uploader" (inside E11)
E23. ApplicationComponent "OCR Scan Utility"
E24. ApplicationComponent "Web Application"

Relationships:
R1. Realization from E10 to E2 "realizes"
R2. Realization from E9 to E1 "realizes"
R3. Serving from E9 to E17 "HTTP"
R4. Realization from E12 to E24 "realizes"
R5. Serving from E15 to E21
R6. Flow from E15 to E10 "TCP"
R7. Realization from E11 to E23 "realizes"
R8. Serving from E18 to E13
R9. Serving from E18 to E20
R10. Triggering from E18 to E22
R11. Triggering from E18 to E14
R12. Serving from E19 to E18
R13. Serving from E22 to E20
R14. Triggering from E22 to E17 "HTTP"
R15. Serving from E16 to E19 "SMB"
R16. Flow from E6 to E8
R17. Flow from E6 to E16
R18. Triggering from E8 to E9 "HTTP"
