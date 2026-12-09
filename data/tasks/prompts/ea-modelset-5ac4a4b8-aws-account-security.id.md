Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 5 hubungan.
Judul: AWS Account Security

Elemen:
E1. Driver "SOC2 audit required for hsoa contract"
E2. Driver "accedential loss of customer data will end the business as surely as a cyberattack"
E3. WorkPackage "internal security review (in progres)"
E4. WorkPackage "AWS Well Architected Review Planned in Q1"
E5. Label "master account root is the only account with authority to perform existential threat level actions, such as deleting a root S3 bucket for any child account."
E6. WorkPackage "Use subaccounts to protect against accidental data loss"
E7. Contract "Service Control Policies"
E8. Label "SCPs restrict permissions availble to child-account users"
E9. Container "Yodata Master Cloud Account"
E10. BusinessActor "master/root" (di dalam E9)
E11. ApplicationComponent "Customer Account"
E12. BusinessRole "FullAwsAccess" (di dalam E9)
E13. ApplicationComponent "Reflex Instance" (di dalam E11)
E14. ApplicationComponent "Customer Data" (di dalam E11)
E15. Grouping "Shared Services Act" (di dalam E9)
E16. Grouping "Yodata Ops Act" (di dalam E9)
E17. Grouping "Customer Accounts" (di dalam E9)
E18. CommunicationNetwork "rl.hsfaffiliates.com" (di dalam E17)
E19. BusinessRole "unified account activity log" (di dalam E15)
E20. BusinessActor "Yodata User Accounts" (di dalam E16)
E21. ApplicationComponent "Customer Specific Services" (di dalam E11)
E22. CommunicationNetwork "bhhs.hsfaffiliates.com" (di dalam E17)
E23. BusinessRole "unified account resource activity log" (di dalam E15)
E24. BusinessRole "admin role" (di dalam E16)
E25. BusinessActor "Customer IAM Accounts" (di dalam E11)
E26. CommunicationNetwork "reflex.bhcre.com" (di dalam E17)
E27. BusinessRole "unified account billing metrics" (di dalam E15)
E28. BusinessRole "security role" (di dalam E16)
E29. CommunicationNetwork "dev.yodata.io" (di dalam E17)
E30. BusinessRole "support role" (di dalam E16)

Hubungan:
R1. Assignment dari E10 ke E12
R2. Realization dari E18 ke E11 "instanceOf"
R3. Influence dari E4 ke E1
R4. Association dari E6 ke E2
R5. Influence dari E3 ke E1
