Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 34 elemen dan 40 hubungan.
Judul: Default View

Elemen:
E1. Container "UiB"
E2. ApplicationInterface "post instance" (di dalam E1)
E3. ApplicationProcess "systemd script"
E4. ApplicationProcess "systemd script"
E5. ApplicationService "report.nrec.no" (di dalam E1)
E6. DataObject "api key"
E7. DataObject "api key"
E8. ApplicationComponent "haproxy" (di dalam E1)
E9. ApplicationProcess "owner script"
E10. DataObject "report db"
E11. ApplicationComponent "report api"
E12. ApplicationComponent "haproxy"
E13. ApplicationComponent "haproxy"
E14. ApplicationComponent "report api"
E15. DataObject "report db"
E16. ApplicationProcess "owner script"
E17. Node "instance"
E18. Node "bgo-proxy"
E19. Node "bgo-db-global"
E20. Node "bgo-report"
E21. Node "bgo-api"
E22. Node "osl-api"
E23. Node "osl-report"
E24. Node "osl-db-global"
E25. Node "osl-proxy"
E26. Node "instance"
E27. Equipment "uib-ha" (di dalam E1)
E28. Equipment "bgo-compute"
E29. Equipment "bgo-controller"
E30. Equipment "osl-controller"
E31. Equipment "osl-compute"
E32. Facility "uib" (di dalam E1)
E33. Facility "bgo"
E34. Facility "osl"

Hubungan:
R1. Serving dari E8 ke E5
R2. Serving dari E8 ke E12
R3. Serving dari E8 ke E13
R4. Serving dari E27 ke E8
R5. Composition dari E32 ke E27
R6. Association dari E2 ke E5
R7. Composition dari E33 ke E29
R8. Composition dari E33 ke E28
R9. Serving dari E29 ke E19
R10. Serving dari E29 ke E21
R11. Serving dari E29 ke E20
R12. Serving dari E29 ke E18
R13. Association dari E19 ke E10
R14. Serving dari E28 ke E17
R15. Serving dari E17 ke E3
R16. Flow dari E3 ke E2
R17. Serving dari E20 ke E11
R18. Serving dari E21 ke E12
R19. Access dengan accessType=Write dari E11 ke E10
R20. Serving dari E12 ke E11
R21. Association dari E6 ke E11
R22. Serving dari E18 ke E9
R23. Access dengan accessType=Write dari E9 ke E10
R24. Composition dari E30 ke E34
R25. Serving dari E30 ke E25
R26. Serving dari E30 ke E24
R27. Serving dari E30 ke E23
R28. Serving dari E30 ke E22
R29. Composition dari E31 ke E34
R30. Serving dari E31 ke E26
R31. Serving dari E22 ke E13
R32. Serving dari E23 ke E14
R33. Association dari E24 ke E15
R34. Serving dari E25 ke E16
R35. Access dengan accessType=Write dari E16 ke E15
R36. Access dengan accessType=Write dari E14 ke E15
R37. Serving dari E13 ke E14
R38. Association dari E7 ke E15
R39. Serving dari E26 ke E4
R40. Flow dari E4 ke E2
