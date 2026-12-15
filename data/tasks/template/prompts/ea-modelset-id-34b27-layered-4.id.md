Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 39 elemen dan 26 hubungan.
Judul: Layered

Elemen:
E1. BusinessActor "Everyone"
E2. BusinessActor "MEEEEEE"
E3. BusinessActor "Not me"
E4. BusinessProcess "Portfolio Journey" (di dalam E1)
E5. BusinessService "IoT Dashboard"
E6. BusinessService "Static Webpage deployment: Zoo-web"
E7. BusinessService "Infrastructural support: Zoo-net"
E8. BusinessService "Knowledge base: MUSEUM"
E9. BusinessProcess "Access online knowledge base" (di dalam E8)
E10. BusinessService "Multimedia"
E11. BusinessProcess "Interaction journey" (di dalam E5)
E12. BusinessProcess "Automation journey" (di dalam E5)
E13. ApplicationComponent "VLC"
E14. ApplicationComponent "retropie"
E15. ApplicationService "Application Service" (di dalam E13)
E16. ApplicationService "Intrusion Detection"
E17. ApplicationComponent "Plex"
E18. ApplicationService "Documentation website"
E19. ApplicationService "Remote access"
E20. ApplicationService "Portfolio website"
E21. ApplicationComponent "G.I.N.G.E.R. docs" (di dalam E18)
E22. ApplicationComponent "docs" (di dalam E18)
E23. ApplicationComponent "Portfolio page" (di dalam E20)
E24. ApplicationService "Mobile App"
E25. ApplicationService "IoT Hub"
E26. ApplicationService "Voice Assistant"
E27. ApplicationService "Wiki"
E28. ApplicationService "Proxy"
E29. ApplicationComponent "Google Assistant" (di dalam E26)
E30. ApplicationService "Landing website"
E31. ApplicationComponent "Home Assistant"
E32. ApplicationComponent "Apache"
E33. ApplicationComponent "Dokuwiki"
E34. ApplicationComponent "Squid Proxy"
E35. ApplicationComponent "VPN"
E36. ApplicationComponent "Landing static page"
E37. ApplicationComponent "SSH"
E38. BusinessService "Old games"
E39. BusinessService "DVD playing"

Hubungan:
R1. Assignment dari E2 ke E8
R2. Assignment dari E2 ke E5
R3. Assignment dari E2 ke E7
R4. Assignment dari E2 ke E10
R5. Serving dari E6 ke E4
R6. Serving dari E27 ke E8
R7. Serving dari E30 ke E6
R8. Serving dari E20 ke E6
R9. Serving dari E24 ke E5
R10. Serving dari E18 ke E6
R11. Association dari E21 ke E22
R12. Serving dari E25 ke E5
R13. Realization dari E31 ke E24
R14. Realization dari E31 ke E25
R15. Realization dari E33 ke E27
R16. Realization dari E32 ke E27
R17. Realization dari E32 ke E24
R18. Realization dari E36 ke E30
R19. Realization dari E32 ke E30
R20. Realization dari E35 ke E19
R21. Realization dari E37 ke E19
R22. Realization dari E34 ke E19
R23. Serving dari E17 ke E10
R24. Serving dari E13 ke E10
R25. Serving dari E14 ke E10
R26. Assignment dari E3 ke E7
