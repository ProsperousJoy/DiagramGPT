Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 1 hubungan.
Judul: cd-environment

Elemen:
E1. Node "cd cluster"
E2. Node "production cluster"
E3. Node "jenkins-agent nodes" (di dalam E1)
E4. Node "prod-like nodes" (di dalam E1)
E5. DataObject "Consul" (di dalam E4)
E6. ApplicationService "proxy" (di dalam E4)
E7. ApplicationFunction "unit" (di dalam E3)
E8. ApplicationFunction "build" (di dalam E3)
E9. ApplicationService "go-demo 1.1" (di dalam E4)
E10. ApplicationService "go-demo-db" (di dalam E4)
E11. ApplicationFunction "staging" (di dalam E3)
E12. ApplicationFunction "prod-like t." (di dalam E3)
E13. ApplicationFunction "prod t." (di dalam E3)
E14. DataObject "Registry" (di dalam E1)
E15. DataObject "Host volume"

Hubungan:
R1. Association dari E14 ke E15
