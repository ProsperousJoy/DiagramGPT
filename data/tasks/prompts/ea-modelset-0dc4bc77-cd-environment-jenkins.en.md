Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 1 relationships.
Title: cd-environment-jenkins

Elements:
E1. Node "cd cluster"
E2. Node "production cluster"
E3. Node "jenkins-agent nodes" (inside E1)
E4. Node "prod-like nodes" (inside E1)
E5. ApplicationService "jenkins-agent" (inside E3)
E6. DataObject "Consul" (inside E4)
E7. ApplicationService "proxy" (inside E4)
E8. ApplicationService "go-demo-db" (inside E4)
E9. ApplicationService "jenkins" (inside E2)
E10. ApplicationService "go-demo 1.1" (inside E4)
E11. DataObject "Registry" (inside E1)
E12. DataObject "Host volume"

Relationships:
R1. Association from E11 to E12
