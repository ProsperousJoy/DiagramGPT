Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 17 hubungan.
Judul: API

Elemen:
E1. ApplicationService "BenefitApplicationEnrollmentService"
E2. ApplicationService "BenefitSponsorshipDirector"
E3. ApplicationService "BenefitSponsorshipService"
E4. DataObject "benefit_application"
E5. DataObject "benefit_sponsorship"
E6. DataObject "BenefitApplicationRenewalJob"
E7. DataObject "ActiveJob"
E8. DataObject "benefit_sponsor_policy"
E9. ApplicationService "Model Serializer"
E10. ApplicationInterface "HTTP Endpoint"
E11. ApplicationInterface "AMQP Publisher"
E12. ApplicationInterface "AMQP Subscriber"
E13. ApplicationService "Reddis"
E14. DataObject "job_logger"
E15. ApplicationService "Sneakers Worker Process"
E16. CommunicationNetwork "VPC Secure Network"
E17. ApplicationService "Direct Exchange"
E18. DataObject "worker_service_config"
E19. Artifact "Event Message"
E20. DataObject "queue_config"
E21. ApplicationService "Fanout Exchange"
E22. ApplicationService "RabbitMQ Exchange"
E23. Artifact "Message"
E24. Artifact "Service Request Message"
E25. ApplicationService "Topic Exchange"
E26. DataObject "controller"
E27. Artifact "Service Response Message"
E28. ApplicationService "RabbitMQ Queue"
E29. Artifact "Logger Message"

Hubungan:
R1. Triggering dari E12 ke E28
R2. Composition dari E22 ke E28
R3. Composition dari E22 ke E22
R4. Specialization dari E21 ke E22
R5. Specialization dari E17 ke E22
R6. Specialization dari E25 ke E22
R7. Assignment dari E11 ke E22
R8. Specialization dari E24 ke E23
R9. Specialization dari E19 ke E23
R10. Specialization dari E27 ke E23
R11. Serving dari E9 ke E11
R12. Serving dari E9 ke E10
R13. Specialization dari E29 ke E23
R14. Access dengan accessType=Write dari E1 ke E4
R15. Composition dari E5 ke E4
R16. Serving dari E3 ke E2
R17. Specialization dari E6 ke E7
