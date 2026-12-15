Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 54 elemen dan 22 hubungan.
Judul: Deployment Model: Data Center View OCP 3.x AWS Reference Architecture (OCP, CF, CNS)

Elemen:
E1. Label "Red Hat OpenShift AWS Reference Architecture. The toplogy used in the reference architecture consists of a single Red Hat OpenShift (OCP) instance and Red Hat Container Native Storage (CNS) instance deployed in a single region with nodes spread across 3 availability zones for resilience. AWS Infrastructure Components: https://access.redhat.com/documentation/en-us/reference_architectures/2018/html/deploying_and_managing_openshift_3.9_on_amazon_web_services/components_and_considerations#aws_infrastructure_components AWS Charge Model: https://access.redhat.com/documentation/en-us/reference_architectures/2018/html/deploying_and_managing_openshift_3.9_on_amazon_web_services/components_and_considerations#aws_infrastructure_charge_model"
E2. Label "Public IPs are assigned to restricted to key entry points."
E3. Label "All master, infrastructure and application nodes have network connectivity between each other."
E4. Device "Bastion Host"
E5. Label "Recommended AWS instance type: r4.xlarge."
E6. Node "OCP Internal Load Balancer (master-internal.domain.com)"
E7. Node "OCP External Load Balancer (master.domain.com)"
E8. Node "OCP Router Load Balancer (*.app.domain.com)"
E9. Container "AWS Availability Zone A"
E10. Container "AWS Availability Zone B"
E11. Container "AWS Availability Zone C"
E12. Container "OCP Infrastructure" (di dalam E10)
E13. Container "Storage" (di dalam E10)
E14. Container "OCP Infrastructure" (di dalam E9)
E15. Container "Storage" (di dalam E9)
E16. Container "OCP Infrastructure" (di dalam E11)
E17. Container "Storage" (di dalam E11)
E18. Node "OCP Master Node 2" (di dalam E12)
E19. Node "OCP Infra Node 2" (di dalam E12)
E20. Node "RH Storage App Node 2" (di dalam E13)
E21. Node "RH Storage Inf Node 2" (di dalam E13)
E22. Node "OCP Master Node 1" (di dalam E14)
E23. Node "OCP Infra Node 1" (di dalam E14)
E24. Node "RH Storage App Node 1" (di dalam E15)
E25. Node "RH Storage Inf Node 1" (di dalam E15)
E26. Node "OCP Master Node 3" (di dalam E16)
E27. Node "OCP Infra Node 3" (di dalam E16)
E28. Node "RH Storage App Node 3" (di dalam E17)
E29. Node "RH Storage Inf Node 3" (di dalam E17)
E30. Container "OCP Application" (di dalam E9)
E31. Container "OCP Application" (di dalam E10)
E32. Container "OCP Application" (di dalam E11)
E33. Node "OCP Application Node A1" (di dalam E30)
E34. Node "OCP Application Node A2" (di dalam E30)
E35. Node "Application Node A3..." (di dalam E30)
E36. Node "OCP Application Node B1" (di dalam E31)
E37. Node "OCP Application Node B2" (di dalam E31)
E38. Node "Application Node B3" (di dalam E31)
E39. Node "OCP Application Node C1" (di dalam E32)
E40. Node "OCP Application Node C2" (di dalam E32)
E41. Node "Application Node C3" (di dalam E32)
E42. TechnologyService "Red Hat Container Native Storage (File, Block, Object)"
E43. Label "Red Hat CNS runs within the OCP Infrastructure Nodes. One CNS instance is deployed in each AWS Availability Zone."
E44. Label "The OCP Metrics and Logging (EFK) feature requires containers to be deployed on block storage. Fault tolerant logging requires 3 containers. In this topology, it would be 3 containers across 3 AWS AZs. Metrics and Logging is nosted on the OCP Infrastructure node."
E45. Container "AWS Availability Zone (Any)"
E46. Label "The container build and CI/CD Jenkins environment is hosted on the OCP Application Nodes."
E47. Label "Red Hat CNS is used to store container images."
E48. Node "RH Storage App Node 4" (di dalam E45)
E49. Label "OCP Application Nodes will host all the containers for the application. That may consist of the application, database, integration middleware and others."
E50. Label "Red Hat CNS is used to provide container persistent volumes."
E51. TechnologyService "AWS EBS Storage"
E52. Label "Red Hat Storage is backed by AWS EBS and can draw from AWS EBS if more storage is needed."
E53. Label "RH Storage App Nodes are to support application needs."
E54. Label "RH Storage Inf Nodes are to support OCP infrastructure needs (image registry, metric, logging)."

Hubungan:
R1. Line dari E24 ke E53
R2. Line dari E25 ke E54
R3. Flow dari E7 ke E18
R4. Flow dari E7 ke E26
R5. Flow dari E7 ke E22
R6. Flow dari E8 ke E23
R7. Flow dari E8 ke E19
R8. Flow dari E8 ke E27
R9. Flow dari E6 ke E22
R10. Flow dari E6 ke E18
R11. Flow dari E6 ke E26
R12. Line dari E2 ke E7
R13. Line dari E2 ke E8
R14. Line dari E2 ke E4
R15. Line dari E44 ke E27
R16. Line dari E44 ke E19
R17. Line dari E44 ke E23
R18. Line dari E47 ke E42
R19. Line dari E52 ke E42
R20. Line dari E42 ke E50
R21. Line dari E42 ke E43
R22. Flow dari E42 ke E51
