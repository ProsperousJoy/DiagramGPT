Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 1 relationships.
Title: cd-environment

Elements:
E1. Node "cd cluster"
E2. Node "production cluster"
E3. Node "jenkins-agent nodes" (inside E1)
E4. Node "prod-like nodes" (inside E1)
E5. DataObject "Consul" (inside E4)
E6. ApplicationService "proxy" (inside E4)
E7. ApplicationFunction "unit" (inside E3)
E8. ApplicationFunction "build" (inside E3)
E9. ApplicationService "go-demo 1.1" (inside E4)
E10. ApplicationService "go-demo-db" (inside E4)
E11. ApplicationFunction "staging" (inside E3)
E12. ApplicationFunction "prod-like t." (inside E3)
E13. ApplicationFunction "prod t." (inside E3)
E14. DataObject "Registry" (inside E1)
E15. DataObject "Host volume"

Relationships:
R1. Association from E14 to E15
