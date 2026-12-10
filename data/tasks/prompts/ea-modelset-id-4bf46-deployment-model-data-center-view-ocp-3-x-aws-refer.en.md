Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 54 elements and 22 relationships.
Title: Deployment Model: Data Center View OCP 3.x AWS Reference Architecture (OCP, CF, CNS)

Elements:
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
E12. Container "OCP Infrastructure" (inside E10)
E13. Container "Storage" (inside E10)
E14. Container "OCP Infrastructure" (inside E9)
E15. Container "Storage" (inside E9)
E16. Container "OCP Infrastructure" (inside E11)
E17. Container "Storage" (inside E11)
E18. Node "OCP Master Node 2" (inside E12)
E19. Node "OCP Infra Node 2" (inside E12)
E20. Node "RH Storage App Node 2" (inside E13)
E21. Node "RH Storage Inf Node 2" (inside E13)
E22. Node "OCP Master Node 1" (inside E14)
E23. Node "OCP Infra Node 1" (inside E14)
E24. Node "RH Storage App Node 1" (inside E15)
E25. Node "RH Storage Inf Node 1" (inside E15)
E26. Node "OCP Master Node 3" (inside E16)
E27. Node "OCP Infra Node 3" (inside E16)
E28. Node "RH Storage App Node 3" (inside E17)
E29. Node "RH Storage Inf Node 3" (inside E17)
E30. Container "OCP Application" (inside E9)
E31. Container "OCP Application" (inside E10)
E32. Container "OCP Application" (inside E11)
E33. Node "OCP Application Node A1" (inside E30)
E34. Node "OCP Application Node A2" (inside E30)
E35. Node "Application Node A3..." (inside E30)
E36. Node "OCP Application Node B1" (inside E31)
E37. Node "OCP Application Node B2" (inside E31)
E38. Node "Application Node B3" (inside E31)
E39. Node "OCP Application Node C1" (inside E32)
E40. Node "OCP Application Node C2" (inside E32)
E41. Node "Application Node C3" (inside E32)
E42. TechnologyService "Red Hat Container Native Storage (File, Block, Object)"
E43. Label "Red Hat CNS runs within the OCP Infrastructure Nodes. One CNS instance is deployed in each AWS Availability Zone."
E44. Label "The OCP Metrics and Logging (EFK) feature requires containers to be deployed on block storage. Fault tolerant logging requires 3 containers. In this topology, it would be 3 containers across 3 AWS AZs. Metrics and Logging is nosted on the OCP Infrastructure node."
E45. Container "AWS Availability Zone (Any)"
E46. Label "The container build and CI/CD Jenkins environment is hosted on the OCP Application Nodes."
E47. Label "Red Hat CNS is used to store container images."
E48. Node "RH Storage App Node 4" (inside E45)
E49. Label "OCP Application Nodes will host all the containers for the application. That may consist of the application, database, integration middleware and others."
E50. Label "Red Hat CNS is used to provide container persistent volumes."
E51. TechnologyService "AWS EBS Storage"
E52. Label "Red Hat Storage is backed by AWS EBS and can draw from AWS EBS if more storage is needed."
E53. Label "RH Storage App Nodes are to support application needs."
E54. Label "RH Storage Inf Nodes are to support OCP infrastructure needs (image registry, metric, logging)."

Relationships:
R1. Line from E24 to E53
R2. Line from E25 to E54
R3. Flow from E7 to E18
R4. Flow from E7 to E26
R5. Flow from E7 to E22
R6. Flow from E8 to E23
R7. Flow from E8 to E19
R8. Flow from E8 to E27
R9. Flow from E6 to E22
R10. Flow from E6 to E18
R11. Flow from E6 to E26
R12. Line from E2 to E7
R13. Line from E2 to E8
R14. Line from E2 to E4
R15. Line from E44 to E27
R16. Line from E44 to E19
R17. Line from E44 to E23
R18. Line from E47 to E42
R19. Line from E52 to E42
R20. Line from E42 to E50
R21. Line from E42 to E43
R22. Flow from E42 to E51
