Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 1 hubungan.
Judul: cd-environment-jenkins

Elemen:
E1. Node "cd cluster"
E2. Node "production cluster"
E3. Node "jenkins-agent nodes" (di dalam E1)
E4. Node "prod-like nodes" (di dalam E1)
E5. ApplicationService "jenkins-agent" (di dalam E3)
E6. DataObject "Consul" (di dalam E4)
E7. ApplicationService "proxy" (di dalam E4)
E8. ApplicationService "go-demo-db" (di dalam E4)
E9. ApplicationService "jenkins" (di dalam E2)
E10. ApplicationService "go-demo 1.1" (di dalam E4)
E11. DataObject "Registry" (di dalam E1)
E12. DataObject "Host volume"

Hubungan:
R1. Association dari E11 ke E12
