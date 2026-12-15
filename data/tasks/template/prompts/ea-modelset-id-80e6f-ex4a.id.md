Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 17 hubungan.
Judul: ex4a

Elemen:
E1. Location "PRO-FIT (A)"
E2. CommunicationNetwork "Internal LAN A" (di dalam E1)
E3. Device "Firewall Cluster A" (di dalam E1)
E4. Device "Media Server A" (di dalam E1)
E5. CommunicationNetwork "GlobalNet VPN"
E6. Location "Home & Away (B)"
E7. Device "Firewall Cluster B" (di dalam E6)
E8. CommunicationNetwork "Internal LAN B" (di dalam E6)
E9. CommunicationNetwork "Internet"
E10. CommunicationNetwork "PSTN"
E11. Device "Media Server B" (di dalam E6)
E12. CommunicationNetwork "WideNet VPN"
E13. Location "Legally Yours (C)"
E14. CommunicationNetwork "Internal LAN C" (di dalam E13)
E15. Device "Firewall Cluster C" (di dalam E13)
E16. Device "Media Server C" (di dalam E13)

Hubungan:
R1. Association dari E5 ke E12
R2. Association dari E5 ke E10
R3. Association dari E5 ke E9
R4. Association dari E12 ke E10
R5. Association dari E12 ke E9
R6. Association dari E7 ke E5
R7. Association dari E7 ke E12
R8. Association dari E8 ke E7
R9. Association dari E11 ke E8
R10. Association dari E15 ke E5
R11. Association dari E15 ke E12
R12. Association dari E14 ke E15
R13. Association dari E16 ke E14
R14. Association dari E3 ke E5
R15. Association dari E3 ke E12
R16. Association dari E2 ke E3
R17. Association dari E4 ke E2
