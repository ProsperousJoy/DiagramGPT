Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 28 hubungan.
Judul: Default View

Elemen:
E1. ApplicationComponent "coredns"
E2. BusinessActor "Client"
E3. ApplicationService "recursor, zone: demo.svc" (di dalam E1)
E4. ApplicationService "alias alias1" (di dalam E3)
E5. ApplicationService "resolver dns-c" (di dalam E3)
E6. ApplicationComponent "dns-c"
E7. ApplicationProcess "dig alias1.demo.svc"
E8. ApplicationProcess "dig alias2.demo.svc"
E9. ApplicationService "alias alias2" (di dalam E3)
E10. ApplicationService "alias alias3" (di dalam E3)
E11. ApplicationService "resolver dns-g" (di dalam E3)
E12. ApplicationComponent "dns-g"
E13. ApplicationProcess "dig alias3.demo.svc"
E14. ApplicationProcess "dig alias4.demo.svc"
E15. ApplicationService "alias alias4" (di dalam E3)
E16. ApplicationService "resolver default" (di dalam E3)
E17. ApplicationComponent "system default DNS"
E18. ApplicationService "alias *" (di dalam E3)
E19. ApplicationProcess "dig alias5.demo.svc"
E20. ApplicationComponent "demo"
E21. ApplicationService "resolver demo" (di dalam E3)

Hubungan:
R1. Triggering dari E2 ke E19
R2. Triggering dari E2 ke E14
R3. Triggering dari E2 ke E13
R4. Triggering dari E2 ke E8
R5. Triggering dari E2 ke E7
R6. Flow dari E5 ke E6 "www.example.com"
R7. Flow dari E5 ke E6 "www.example.org"
R8. Flow dari E11 ke E12 "www.example.net"
R9. Triggering dari E4 ke E5
R10. Flow dari E4 ke E7 "TTL:11 A:[93.184.216.34]"
R11. Flow dari E9 ke E8 "TTL:12 A:[10.0.0.1,10.0.0.2]"
R12. Triggering dari E10 ke E11
R13. Flow dari E10 ke E13 "TTL:13 A:[10.0.0.1,10.0.0.2,93.184.216.34]"
R14. Triggering dari E15 ke E16
R15. Flow dari E15 ke E14 "TTL:14 A:[93.184.216.34]"
R16. Flow dari E16 ke E17 "www.example.net"
R17. Flow dari E18 ke E19 "TTL:15 A:[10.1.1.1]"
R18. Triggering dari E18 ke E21
R19. Flow dari E21 ke E20 "alias5.demo.svc"
R20. Flow dari E6 ke E5 "A:[93.184.216.34]"
R21. Flow dari E12 ke E11 "A:[93.184.216.34]"
R22. Flow dari E7 ke E4 "alias1.demo.svc"
R23. Flow dari E8 ke E9 "alias2.demo.svc"
R24. Flow dari E13 ke E10 "alias3.demo.svc"
R25. Flow dari E14 ke E15 "alias4.demo.svc"
R26. Flow dari E19 ke E18 "alias5.demo.svc"
R27. Flow dari E17 ke E16 "A:[93.184.216.34]"
R28. Flow dari E20 ke E21 "A:[10.1.1.1]"
