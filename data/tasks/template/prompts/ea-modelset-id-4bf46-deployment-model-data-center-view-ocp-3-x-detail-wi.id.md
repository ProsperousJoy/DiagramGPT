Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 42 elemen dan 12 hubungan.
Judul: Deployment Model: Data Center View OCP 3.x Detail with Web Traffic (Phase 2 )

Elemen:
E1. Container "Remote Data Center"
E2. Container "Disaster Data Center"
E3. Node "Red Hat Satellite Server" (di dalam E1)
E4. Node "Red Hat Container Ready Storage Node DR1" (di dalam E2)
E5. Node "Red Hat Container Ready Storage Node DR2" (di dalam E2)
E6. Node "Red Hat Satellite Capsule Node DR" (di dalam E2)
E7. Container "AWS Availaiblity Zone A"
E8. Container "AWS Availability Zone B"
E9. Node "OCP Load Balancer"
E10. Node "Ansible Tower Load Balancer"
E11. Device "Bastion Host" (di dalam E7)
E12. Device "Bastion Host 2" (di dalam E8)
E13. Node "Red Hat Container Ready Storage Node DR3" (di dalam E2)
E14. Node "Ansible Tower Node DR1" (di dalam E2)
E15. Node "Ansible Tower Database Node DR1" (di dalam E2)
E16. Container "AWS Availability Zone A"
E17. Container "AWS Availability Zone B"
E18. Container "AWS Availability Zone C"
E19. Node "OCP Master Node 1" (di dalam E16)
E20. Node "OCP Infra Node 1" (di dalam E16)
E21. Node "Ansible Tower (active) Node 1" (di dalam E16)
E22. Node "Red Hat Container Ready Storage Node 1" (di dalam E16)
E23. Node "OCP Master Node 2" (di dalam E17)
E24. Node "OCP Infra Node 2" (di dalam E17)
E25. Node "Ansible Tower (active) Node 2" (di dalam E17)
E26. Node "Red Hat Container Ready Storage Node 2" (di dalam E17)
E27. Node "OCP Master Node 3" (di dalam E18)
E28. Node "OCP Infra Node 3" (di dalam E18)
E29. Node "Ansible Tower (active) Node 3" (di dalam E18)
E30. Node "Red Hat Container Ready Storage Node 3" (di dalam E18)
E31. Node "Ansible Tower Database (active) in Zone A" (di dalam E16)
E32. Node "Ansible Tower Database (passive) in Zone B" (di dalam E17)
E33. Node "Ansible Tower Database (passive) in Zone C" (di dalam E18)
E34. Node "Red Hat Satellite Capsule Node 2" (di dalam E17)
E35. Node "Red Hat Satellite Capsule Node 3" (di dalam E18)
E36. Node "Red Hat Satellite Capsule Node 1" (di dalam E16)
E37. Node "OCP Application Node A1" (di dalam E16)
E38. Node "OCP Application Node A2" (di dalam E16)
E39. Node "OCP Application Node B1" (di dalam E17)
E40. Node "OCP Application Node B2" (di dalam E17)
E41. Node "OCP Application Node C1" (di dalam E18)
E42. Node "OCP Application Node C2" (di dalam E18)

Hubungan:
R1. Flow dari E28 ke E41
R2. Flow dari E28 ke E42
R3. Flow dari E20 ke E37
R4. Flow dari E20 ke E38
R5. Flow dari E24 ke E39
R6. Flow dari E24 ke E40
R7. Flow dari E10 ke E21
R8. Flow dari E10 ke E25
R9. Flow dari E10 ke E29
R10. Flow dari E9 ke E20
R11. Flow dari E9 ke E24
R12. Flow dari E9 ke E28
