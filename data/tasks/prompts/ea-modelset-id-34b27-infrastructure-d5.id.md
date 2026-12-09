Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 44 elemen dan 25 hubungan.
Judul: Infrastructure D5

Elemen:
E1. Grouping "eeyore"
E2. CommunicationNetwork "reinaart"
E3. Path "ethernet (rhincodon)" (di dalam E2)
E4. Container "Storage"
E5. Node "raspberry pi 4" (di dalam E2)
E6. Device "TV" (di dalam E2)
E7. Path "Wi-Fi (eeyore)" (di dalam E1)
E8. Node "lutra: mini server" (di dalam E4)
E9. Device "Printer" (di dalam E1)
E10. ApplicationComponent "Home Assistant" (di dalam E5)
E11. ApplicationComponent "WebOs" (di dalam E6)
E12. Node "martes: chromebook" (di dalam E4)
E13. ApplicationComponent "MySQL database" (di dalam E5)
E14. Node "telenet: modem/router" (di dalam E1)
E15. Node "Phillips WIZ connected bulb" (di dalam E1)
E16. Device "security camera" (di dalam E2)
E17. Node "Tuya smart switches" (di dalam E1)
E18. ApplicationComponent "Camera web server" (di dalam E16)
E19. Device "Desktop PC" (di dalam E2)
E20. Node "router (carcharadon)" (di dalam E2)
E21. Path "ethernet (telenet)"
E22. Grouping "aslan: DMZ vlan"
E23. Node "gonatus: switch" (di dalam E22)
E24. Path "Wi-Fi (rhincodon)" (di dalam E2)
E25. Device "gulo: laptop" (di dalam E2)
E26. Node "chromecast" (di dalam E2)
E27. Device "aquila: phone" (di dalam E2)
E28. Path "ethernet (gonatus)" (di dalam E22)
E29. Node "nest mini" (di dalam E2)
E30. Device "milvago: phone" (di dalam E2)
E31. Node "entertainment system" (di dalam E22)
E32. Node "main server" (di dalam E22)
E33. Node "back-up server" (di dalam E22)
E34. Node "file server" (di dalam E22)
E35. ApplicationComponent "VLC" (di dalam E31)
E36. Device "ROM USB" (di dalam E22)
E37. ApplicationComponent "Museum" (di dalam E32)
E38. ApplicationComponent "sftp server" (di dalam E34)
E39. SystemSoftware "DVD Player" (di dalam E31)
E40. Device "external storage" (di dalam E22)
E41. ApplicationComponent "Squid Proxy" (di dalam E32)
E42. ApplicationComponent "arctos pay-attention" (di dalam E34)
E43. ApplicationComponent "Glances server" (di dalam E34)
E44. ApplicationComponent "Intrusion detection system (IDS)" (di dalam E32)

Hubungan:
R1. Triggering dari E33 ke E28 "192.168.0.25"
R2. Triggering dari E34 ke E28 "192.168.0.27"
R3. Triggering dari E32 ke E28 "192.168.0.24"
R4. Triggering dari E31 ke E28 "192.168.0.26"
R5. Association dari E36 ke E31
R6. Triggering dari E23 ke E21 "192.168.0.23"
R7. Association dari E40 ke E34
R8. Triggering dari E28 ke E23 "192.168.0.23"
R9. Association dari E14 ke E7 "192.168.0.28"
R10. Triggering dari E15 ke E7
R11. Triggering dari E9 ke E7 "192.168.0.28"
R12. Triggering dari E17 ke E7
R13. Triggering dari E21 ke E14 "192.168.0.1"
R14. Triggering dari E24 ke E20 "192.168.2.1"
R15. Triggering dari E27 ke E24
R16. Triggering dari E26 ke E24
R17. Triggering dari E3 ke E20 "192.168.2.1"
R18. Triggering dari E20 ke E21 "192.168.0.21"
R19. Triggering dari E16 ke E3 "192.168.2.23"
R20. Triggering dari E29 ke E24
R21. Triggering dari E19 ke E3 "192.168.2.21"
R22. Triggering dari E30 ke E24
R23. Triggering dari E6 ke E3 "192.168.2.22"
R24. Triggering dari E25 ke E24
R25. Triggering dari E5 ke E3 "192.168.2.20"
