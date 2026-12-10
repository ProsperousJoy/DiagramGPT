Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 28 relationships.
Title: Default View

Elements:
E1. ApplicationComponent "coredns"
E2. BusinessActor "Client"
E3. ApplicationService "recursor, zone: demo.svc" (inside E1)
E4. ApplicationService "alias alias1" (inside E3)
E5. ApplicationService "resolver dns-c" (inside E3)
E6. ApplicationComponent "dns-c"
E7. ApplicationProcess "dig alias1.demo.svc"
E8. ApplicationProcess "dig alias2.demo.svc"
E9. ApplicationService "alias alias2" (inside E3)
E10. ApplicationService "alias alias3" (inside E3)
E11. ApplicationService "resolver dns-g" (inside E3)
E12. ApplicationComponent "dns-g"
E13. ApplicationProcess "dig alias3.demo.svc"
E14. ApplicationProcess "dig alias4.demo.svc"
E15. ApplicationService "alias alias4" (inside E3)
E16. ApplicationService "resolver default" (inside E3)
E17. ApplicationComponent "system default DNS"
E18. ApplicationService "alias *" (inside E3)
E19. ApplicationProcess "dig alias5.demo.svc"
E20. ApplicationComponent "demo"
E21. ApplicationService "resolver demo" (inside E3)

Relationships:
R1. Triggering from E2 to E19
R2. Triggering from E2 to E14
R3. Triggering from E2 to E13
R4. Triggering from E2 to E8
R5. Triggering from E2 to E7
R6. Flow from E5 to E6 "www.example.com"
R7. Flow from E5 to E6 "www.example.org"
R8. Flow from E11 to E12 "www.example.net"
R9. Triggering from E4 to E5
R10. Flow from E4 to E7 "TTL:11 A:[93.184.216.34]"
R11. Flow from E9 to E8 "TTL:12 A:[10.0.0.1,10.0.0.2]"
R12. Triggering from E10 to E11
R13. Flow from E10 to E13 "TTL:13 A:[10.0.0.1,10.0.0.2,93.184.216.34]"
R14. Triggering from E15 to E16
R15. Flow from E15 to E14 "TTL:14 A:[93.184.216.34]"
R16. Flow from E16 to E17 "www.example.net"
R17. Flow from E18 to E19 "TTL:15 A:[10.1.1.1]"
R18. Triggering from E18 to E21
R19. Flow from E21 to E20 "alias5.demo.svc"
R20. Flow from E6 to E5 "A:[93.184.216.34]"
R21. Flow from E12 to E11 "A:[93.184.216.34]"
R22. Flow from E7 to E4 "alias1.demo.svc"
R23. Flow from E8 to E9 "alias2.demo.svc"
R24. Flow from E13 to E10 "alias3.demo.svc"
R25. Flow from E14 to E15 "alias4.demo.svc"
R26. Flow from E19 to E18 "alias5.demo.svc"
R27. Flow from E17 to E16 "A:[93.184.216.34]"
R28. Flow from E20 to E21 "A:[10.1.1.1]"
