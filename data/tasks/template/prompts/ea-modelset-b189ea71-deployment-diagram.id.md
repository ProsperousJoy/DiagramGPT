Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 18 hubungan.
Judul: Deployment Diagram

Elemen:
E1. ApplicationComponent "Web Server"
E2. ApplicationComponent "Database"
E3. Node "Synology NAS TS-218"
E4. SystemSoftware "Docker" (di dalam E3)
E5. CommunicationNetwork "dms_net (network)" (di dalam E4)
E6. BusinessActor "User"
E7. Device "Computer"
E8. SystemSoftware "WebBrowser" (di dalam E7)
E9. SystemSoftware "NGINX 1.17 (on Alpine)" (di dalam E5)
E10. SystemSoftware "MySQL 8.0 (on Debian Linux 10)" (di dalam E5)
E11. SystemSoftware "OCRmyPDF 9.7 (on Debian Linux 10)" (di dalam E5)
E12. SystemSoftware "PHP 7.3 FPM (on Alpine)" (di dalam E5)
E13. TechnologyInterface "/logs" (di dalam E11)
E14. TechnologyFunction "OCRmyPDF" (di dalam E11)
E15. SystemSoftware "Laravel 7.4.0" (di dalam E12)
E16. Device "Brother MFC - J4625DW (Scanner)"
E17. SystemSoftware "DMS Light 1.0 (webapp)" (di dalam E15)
E18. TechnologyProcess "watcher" (di dalam E11)
E19. TechnologyInterface "/inbox" (di dalam E11)
E20. TechnologyInterface "/err" (di dalam E11)
E21. TechnologyInterface "/storage" (di dalam E12)
E22. TechnologyFunction "uploader" (di dalam E11)
E23. ApplicationComponent "OCR Scan Utility"
E24. ApplicationComponent "Web Application"

Hubungan:
R1. Realization dari E10 ke E2 "realizes"
R2. Realization dari E9 ke E1 "realizes"
R3. Serving dari E9 ke E17 "HTTP"
R4. Realization dari E12 ke E24 "realizes"
R5. Serving dari E15 ke E21
R6. Flow dari E15 ke E10 "TCP"
R7. Realization dari E11 ke E23 "realizes"
R8. Serving dari E18 ke E13
R9. Serving dari E18 ke E20
R10. Triggering dari E18 ke E22
R11. Triggering dari E18 ke E14
R12. Serving dari E19 ke E18
R13. Serving dari E22 ke E20
R14. Triggering dari E22 ke E17 "HTTP"
R15. Serving dari E16 ke E19 "SMB"
R16. Flow dari E6 ke E8
R17. Flow dari E6 ke E16
R18. Triggering dari E8 ke E9 "HTTP"
