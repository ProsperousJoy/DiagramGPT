Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 50 elements and 0 relationships.
Title: Actor Component Service View

Elements:
E1. BusinessActor "Assisted & Unassisted Individuals"
E2. BusinessActor "Medicaid Eligible & Mixed HHs"
E3. BusinessActor "Brokers"
E4. BusinessActor "Call Center Reps"
E5. BusinessActor "beWellnm Staff"
E6. BusinessActor "Issuers"
E7. BusinessActor "Accouting Staff"
E8. BusinessActor "Fed Agencies (CMS, IRS, FFM)"
E9. BusinessActor "beWellnm SHOP System"
E10. Grouping "IdeaCrew Benefits System Components"
E11. ApplicationComponent "Benefits Marketplace" (inside E10)
E12. ApplicationComponent "EDI Journal" (inside E10)
E13. ApplicationComponent "Benefits Back Office" (inside E10)
E14. ApplicationComponent "Analytics & Reporting" (inside E10)
E15. ApplicationComponent "Benefits Ledger" (inside E10)
E16. ApplicationComponent "Billing & Invoice Engine" (inside E10)
E17. ApplicationComponent "Notice Engine" (inside E10)
E18. ApplicationInterface "Affordable Care Act API/Canonical Vocabulary/SAML/SOAP"
E19. CommunicationNetwork "AMQP/HTTP"
E20. Grouping "Wells Fargo"
E21. Grouping "IdeaCrew Enterprise Services"
E22. Grouping "HSD Medicaid System"
E23. Grouping "beWellnm Print Shop"
E24. Grouping "IdeaCrew CI"
E25. TechnologyService "Online Payment Processing" (inside E20)
E26. TechnologyService "MongoDB NoSQL" (inside E21)
E27. TechnologyService "MAGI In the Cloud" (inside E21)
E28. TechnologyService "AWS S3 Storage" (inside E21)
E29. TechnologyService "AWS Connect" (inside E21)
E30. TechnologyService "Account Transfer Service" (inside E22)
E31. TechnologyService "Print & Postage Service" (inside E23)
E32. TechnologyService "Github Version Control" (inside E24)
E33. TechnologyService "Lockbox Payment Processing" (inside E20)
E34. TechnologyService "PostgreSql RDBMS" (inside E21)
E35. TechnologyService "SMTP/SMS Service" (inside E21)
E36. TechnologyService "Elastic Search Logging" (inside E21)
E37. TechnologyService "SugarCRM" (inside E21)
E38. TechnologyService "Eligibility Determination Service" (inside E22)
E39. TechnologyService "Jenkins Continuous Integration" (inside E24)
E40. TechnologyService "RabbitMQ Message Broker" (inside E21)
E41. TechnologyService "SFTP Service" (inside E21)
E42. TechnologyService "Slack Messaging" (inside E21)
E43. TechnologyService "Redmine Issue Tracking" (inside E21)
E44. Grouping "FDSH Hub" (inside E22)
E45. TechnologyService "RIDP Service" (inside E44)
E46. TechnologyService "EDI B2B Gateway" (inside E21)
E47. TechnologyService "Document Management" (inside E21)
E48. TechnologyService "Identity Management" (inside E21)
E49. TechnologyService "Security Monitoring" (inside E21)
E50. TechnologyService "VLP Service" (inside E44)

Relationships:
