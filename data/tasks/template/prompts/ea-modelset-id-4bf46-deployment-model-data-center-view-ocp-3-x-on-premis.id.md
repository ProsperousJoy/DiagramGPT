Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 46 elemen dan 20 hubungan.
Judul: Deployment Model: Data Center View OCP 3.x On-Premise Reference Architecture (OCP, CF, CNS)

Elemen:
E1. Label "Red Hat OpenShift On Premise Reference Architecture. The toplogy used in the reference architecture consists of a single Red Hat OpenShift (OCP) instance and Red Hat Container Native Storage (CNS) instance deployed in a single data center."
E2. Label "Instances should be at a minimum to be 4 vCPU with at least 32 gb of ram and 40 gb of disk. See documentation for more details."
E3. Label "OCP comes with a load balancer. However you can use F5 or other supported options."
E4. Label "Public IPs are assigned to restricted to key entry points."
E5. Label "All master, infrastructure and application nodes have network connectivity between each other."
E6. Node "OCP External Load Balancer (master.domain.com)"
E7. Node "OCP Router Load Balancer (*.app.domain.com)"
E8. Label "All nodes can be RHEL or RHEL Atomic however it is recommended that OCP Application Nodes are RHEL Atomic."
E9. Device "Bastion Host"
E10. Node "OCP Internal Load Balancer (master-internal.domain.com)"
E11. Container "Data Center Rack A"
E12. Container "Data Center Rack B"
E13. Container "Data Center Rack C"
E14. Container "Data Center Rack Any"
E15. Node "OCP Master Node 1" (di dalam E11)
E16. Node "OCP Infra Node 1" (di dalam E11)
E17. Node "OCP Application Node A1" (di dalam E11)
E18. Node "OCP Master Node 2" (di dalam E12)
E19. Node "OCP Infra Node 2" (di dalam E12)
E20. Node "OCP Application Node B1" (di dalam E12)
E21. Node "OCP Master Node 3" (di dalam E13)
E22. Node "OCP Infra Node 3" (di dalam E13)
E23. Node "OCP Application Node C1" (di dalam E13)
E24. Node "RH Storage App Node 4" (di dalam E14)
E25. Node "OCP Application Node A2" (di dalam E11)
E26. Node "OCP Application Node B2" (di dalam E12)
E27. Node "OCP Application Node C2" (di dalam E13)
E28. Node "RH Storage App Node 1" (di dalam E11)
E29. Node "RH Storage Inf Node 1" (di dalam E11)
E30. Node "Storage 2 (File, Block, Object)" (di dalam E11)
E31. Node "RH Storage App Node 3" (di dalam E13)
E32. Node "RH Storage Inf Node 3" (di dalam E13)
E33. Node "RH Storage App Node 2" (di dalam E12)
E34. Node "RH Storage Inf Node 2" (di dalam E12)
E35. Node "Application Node A3..." (di dalam E11)
E36. Node "Application Node B3" (di dalam E12)
E37. Node "Application Node C3" (di dalam E13)
E38. Label "The OCP Metrics and Logging (EFK) feature requires containers to be deployed on block storage. Fault tolerant logging requires 3 containers. In this topology, it would be 3 containers across 3 racks. Metrics and Logging is nosted on the OCP Infrastructure node."
E39. Label "The container build and CI/CD Jenkins environment is hosted on the OCP Application Nodes."
E40. Label "Red Hat CNS is used to store container images."
E41. Label "Red Hat CNS runs within the OCP Infrastructure Nodes. One CNS instance is deployed in each rack."
E42. TechnologyService "Red Hat Container Native Storage (File, Block, Object)"
E43. Label "OCP Application Nodes will host all the containers for the application. That may consist of the application, database, integration middleware and others."
E44. Label "Red Hat CNS is used to provide container persistent volumes."
E45. Label "RH Storage App Nodes support application storage needs."
E46. Label "RH Storage Inf Nodes support OCP infrastructure needs (image registry, metrics, logging)."

Hubungan:
R1. Line dari E28 ke E45
R2. Line dari E29 ke E46
R3. Flow dari E6 ke E18
R4. Flow dari E6 ke E21
R5. Flow dari E6 ke E15
R6. Flow dari E7 ke E16
R7. Flow dari E7 ke E19
R8. Flow dari E7 ke E22
R9. Flow dari E10 ke E15
R10. Flow dari E10 ke E18
R11. Flow dari E10 ke E21
R12. Line dari E4 ke E6
R13. Line dari E4 ke E7
R14. Line dari E4 ke E9
R15. Line dari E38 ke E22
R16. Line dari E38 ke E19
R17. Line dari E38 ke E16
R18. Line dari E40 ke E42
R19. Line dari E42 ke E44
R20. Line dari E42 ke E41
