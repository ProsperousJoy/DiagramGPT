Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 34 elements and 40 relationships.
Title: Default View

Elements:
E1. Container "UiB"
E2. ApplicationInterface "post instance" (inside E1)
E3. ApplicationProcess "systemd script"
E4. ApplicationProcess "systemd script"
E5. ApplicationService "report.nrec.no" (inside E1)
E6. DataObject "api key"
E7. DataObject "api key"
E8. ApplicationComponent "haproxy" (inside E1)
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
E27. Equipment "uib-ha" (inside E1)
E28. Equipment "bgo-compute"
E29. Equipment "bgo-controller"
E30. Equipment "osl-controller"
E31. Equipment "osl-compute"
E32. Facility "uib" (inside E1)
E33. Facility "bgo"
E34. Facility "osl"

Relationships:
R1. Serving from E8 to E5
R2. Serving from E8 to E12
R3. Serving from E8 to E13
R4. Serving from E27 to E8
R5. Composition from E32 to E27
R6. Association from E2 to E5
R7. Composition from E33 to E29
R8. Composition from E33 to E28
R9. Serving from E29 to E19
R10. Serving from E29 to E21
R11. Serving from E29 to E20
R12. Serving from E29 to E18
R13. Association from E19 to E10
R14. Serving from E28 to E17
R15. Serving from E17 to E3
R16. Flow from E3 to E2
R17. Serving from E20 to E11
R18. Serving from E21 to E12
R19. Access with accessType=Write from E11 to E10
R20. Serving from E12 to E11
R21. Association from E6 to E11
R22. Serving from E18 to E9
R23. Access with accessType=Write from E9 to E10
R24. Composition from E30 to E34
R25. Serving from E30 to E25
R26. Serving from E30 to E24
R27. Serving from E30 to E23
R28. Serving from E30 to E22
R29. Composition from E31 to E34
R30. Serving from E31 to E26
R31. Serving from E22 to E13
R32. Serving from E23 to E14
R33. Association from E24 to E15
R34. Serving from E25 to E16
R35. Access with accessType=Write from E16 to E15
R36. Access with accessType=Write from E14 to E15
R37. Serving from E13 to E14
R38. Association from E7 to E15
R39. Serving from E26 to E4
R40. Flow from E4 to E2
