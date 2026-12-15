Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 17 relationships.
Title: API

Elements:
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

Relationships:
R1. Triggering from E12 to E28
R2. Composition from E22 to E28
R3. Composition from E22 to E22
R4. Specialization from E21 to E22
R5. Specialization from E17 to E22
R6. Specialization from E25 to E22
R7. Assignment from E11 to E22
R8. Specialization from E24 to E23
R9. Specialization from E19 to E23
R10. Specialization from E27 to E23
R11. Serving from E9 to E11
R12. Serving from E9 to E10
R13. Specialization from E29 to E23
R14. Access with accessType=Write from E1 to E4
R15. Composition from E5 to E4
R16. Serving from E3 to E2
R17. Specialization from E6 to E7
