Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 5 relationships.
Title: AWS Account Security

Elements:
E1. Driver "SOC2 audit required for hsoa contract"
E2. Driver "accedential loss of customer data will end the business as surely as a cyberattack"
E3. WorkPackage "internal security review (in progres)"
E4. WorkPackage "AWS Well Architected Review Planned in Q1"
E5. Label "master account root is the only account with authority to perform existential threat level actions, such as deleting a root S3 bucket for any child account."
E6. WorkPackage "Use subaccounts to protect against accidental data loss"
E7. Contract "Service Control Policies"
E8. Label "SCPs restrict permissions availble to child-account users"
E9. Container "Yodata Master Cloud Account"
E10. BusinessActor "master/root" (inside E9)
E11. ApplicationComponent "Customer Account"
E12. BusinessRole "FullAwsAccess" (inside E9)
E13. ApplicationComponent "Reflex Instance" (inside E11)
E14. ApplicationComponent "Customer Data" (inside E11)
E15. Grouping "Shared Services Act" (inside E9)
E16. Grouping "Yodata Ops Act" (inside E9)
E17. Grouping "Customer Accounts" (inside E9)
E18. CommunicationNetwork "rl.hsfaffiliates.com" (inside E17)
E19. BusinessRole "unified account activity log" (inside E15)
E20. BusinessActor "Yodata User Accounts" (inside E16)
E21. ApplicationComponent "Customer Specific Services" (inside E11)
E22. CommunicationNetwork "bhhs.hsfaffiliates.com" (inside E17)
E23. BusinessRole "unified account resource activity log" (inside E15)
E24. BusinessRole "admin role" (inside E16)
E25. BusinessActor "Customer IAM Accounts" (inside E11)
E26. CommunicationNetwork "reflex.bhcre.com" (inside E17)
E27. BusinessRole "unified account billing metrics" (inside E15)
E28. BusinessRole "security role" (inside E16)
E29. CommunicationNetwork "dev.yodata.io" (inside E17)
E30. BusinessRole "support role" (inside E16)

Relationships:
R1. Assignment from E10 to E12
R2. Realization from E18 to E11 "instanceOf"
R3. Influence from E4 to E1
R4. Association from E6 to E2
R5. Influence from E3 to E1
