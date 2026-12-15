Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 94 elements and 72 relationships.
Title: Deployment Model: Data Center View OCP 3.x Detail

Elements:
E1. Label "Cloud Native Architecture based off of Red Hat OpenShift AWS Reference Architecture. The toplogy used in this architecture consists of a single Red Hat OpenShift instance deployed in a single region with master and infrastructure nodes spread across 3 availability zones for resilience. When in disaster recovery, the master's node data (script), external certificates (scripts), AWS objects (scripts), storage (RH Storage) needs to be exported to another region. Red Hat Cloudforms and Red Hat Ansible automation scripts can help with cold or warm DR."
E2. Label "Public IPs are assigned to restricted to key entry points."
E3. Label "All OCP master, OCP infrastructure and OCP application nodes have network connectivity between each other."
E4. Label "DR is constantly receiving storage and installation/patch media to help meet RPO of 1 hour and RTO of 4 hours."
E5. Container "Remote Data Center"
E6. Container "Disaster Data Center"
E7. Node "Red Hat Satellite Server" (inside E5)
E8. Node "Red Hat Container Ready Storage Node DR1" (inside E6)
E9. Node "Red Hat Container Ready Storage Node DR2" (inside E6)
E10. Node "Red Hat Satellite Capsule Node DR" (inside E6)
E11. Label "Red Hat Satellite agents and Insights agents installed on all RHEL based hosts."
E12. Label "Implemented by AWS ELB."
E13. Label "VPN connection between remote data center and AWS."
E14. Node "Red Hat Container Ready Storage Node DR3" (inside E6)
E15. Node "Ansible Tower Node DR1" (inside E6)
E16. Node "Ansible Tower Database Node DR1" (inside E6)
E17. Container "AWS Availaiblity Zone A"
E18. Container "AWS Availability Zone B"
E19. Node "OCP Router Load Balancer (*.app.domain.com)"
E20. Node "OCP External Load Balancer (master.domain.com)"
E21. Node "OCP Internal Load Balancer (master-internal.domain.com)"
E22. Node "Ansible Tower Load Balancer"
E23. Device "Bastion Host" (inside E17)
E24. Device "Bastion Host 2" (inside E18)
E25. Label "OCP master nodes are replicas of each other and are synced via peer to peer."
E26. Label "Storage instances are m4.2xlarge (8 vCPU, 32gb mem) on RHEL."
E27. Label "Bastion is t2.micro (1 vCPU, 1gb mem) on RHEL."
E28. Container "AWS Availability Zone A"
E29. Container "AWS Availability Zone B"
E30. Container "AWS Availability Zone C"
E31. Container "Container as a Service" (inside E28)
E32. Container "Virtual Machines Hosting" (inside E28)
E33. Container "Management" (inside E28)
E34. Container "Storage" (inside E28)
E35. Node "OCP Master Node 2" (inside E29)
E36. Node "OCP Infra Node 2" (inside E29)
E37. Node "Ansible Tower (active) Node 2" (inside E29)
E38. Node "Red Hat Container Ready Storage Node 2" (inside E29)
E39. Node "OCP Master Node 3" (inside E30)
E40. Node "OCP Infra Node 3" (inside E30)
E41. Node "Ansible Tower (active) Node 3" (inside E30)
E42. Node "Red Hat Container Ready Storage Node 3" (inside E30)
E43. Node "OCP Master Node 1" (inside E31)
E44. Node "OCP Infra Node 1" (inside E31)
E45. Node "Virtual Machine Node A1" (inside E32)
E46. Node "Ansible Tower (active) Node 1" (inside E33)
E47. Node "Red Hat Container Ready Storage Node 1" (inside E34)
E48. Node "Virtual Machine Node A2" (inside E32)
E49. Node "Ansible Tower Database (passive) in Zone B" (inside E29)
E50. TechnologyFunction "Kubernetes API Pod 2" (inside E29)
E51. TechnologyFunction "Container Registry Pod 2" (inside E29)
E52. TechnologyService "Container Persistent Volume, Block and Object Storage for Zone B" (inside E29)
E53. TechnologyFunction "Kubernetes API Pod 3" (inside E30)
E54. TechnologyFunction "Container Registry Pod 3" (inside E30)
E55. Node "Ansible Tower Database (passive) in Zone C" (inside E30)
E56. TechnologyService "Container Persistent Volume, Block and Object Storage for Zone C" (inside E30)
E57. TechnologyFunction "Kubernetes API Pod 1" (inside E31)
E58. TechnologyFunction "Container Registry Pod 1" (inside E31)
E59. Node "Ansible Tower Database (active) in Zone A" (inside E33)
E60. TechnologyService "Container Persistent Volume, Block and Object Storage for Zone A" (inside E34)
E61. TechnologyFunction "Router Pod 2" (inside E29)
E62. TechnologyFunction "Router Pod 3" (inside E30)
E63. TechnologyFunction "Router Pod 1" (inside E31)
E64. Node "Red Hat Satellite Capsule Node 2" (inside E29)
E65. Node "Red Hat Satellite Capsule Node 3" (inside E30)
E66. Node "Red Hat Satellite Capsule Node 1" (inside E33)
E67. Node "OCP Application Node A1" (inside E31)
E68. Node "OCP Application Node A2" (inside E31)
E69. Node "OCP Application Node B1" (inside E29)
E70. Node "OCP Application Node B2" (inside E29)
E71. Node "Virtual Machine Node B1" (inside E29)
E72. Node "OCP Application Node C1" (inside E30)
E73. Node "OCP Application Node C2" (inside E30)
E74. Node "Virtual Machine Node C1" (inside E30)
E75. Label "Used for executing disaster recovery and other automation scripts. Ansible Tower instances are m4.xlarge (4 vCPU, 16gb mem) on RHEL. Future: Containerization."
E76. Label "OCP master and OCP infrastructure Nodes are m4.xlarge (4 vCPU, 16gb mem) on RHEL."
E77. Label "You can easily add add more container capacity by adding more OCP Application Nodes."
E78. Label "Generally speaking, each Cloudforms instance can support 400 EC2 instances."
E79. Node "AWS EBS and S3 Storage for Zone A"
E80. Node "EFS Container Storage for Zone A"
E81. Node "AWS EBS and S3 Storage for Zone B"
E82. Node "AWS EBS and S3 Storage for Zone C"
E83. Node "EFS Container Storage for Zone C"
E84. Label "Data will be replicated peer to peer by RH Storage. When more capacity or performance is needed, we can up the EC2 instance type or draw on more storage via AWS EBS."
E85. Node "EFS Container Storage for Zone B"
E86. Label "Application container are t2.large (2 vCPU, 8gb mem) on RHEL Atomic. With 6 nodes, you have a total capacity of 48gb. Most containers are 2gb therefore 24 containers can be moving across 3 zones. Application containers can be used to host applications, building new containers, RH Single Sign On, Jenkins server (CI/CD), JBoss middleware, databases and any other docker based containers."
E87. Label "Red Hat Storage will draw storage from AWS EBS."
E88. Label "The OCP Metrics and Logging (ELK) feature requires containers to be deployed with block storage. Fault tolerant logging requires 3 containers. In this topology, it would be 3 containers across 3 AWS AZs."
E89. Label "Cloudforms instances are m4.xlarge (4 vCPU, 16gb mem). Future: Containerization."
E90. Label "VMs and Red Hat OpenShift can live side-by-side. The Red Hat management layer can manage both container and VMs."
E91. Label "Satellite Capsule instances are i3.xlarge (4 vCPU, 30.5gb mem, 1tb SSD) storage optimized on RHEL."
E92. Label "To replicate data off region for disaster recovery, there is a group of 3 Red Hat Storage servers somewhere else (other AWS region, other public cloud or on premises data center)."
E93. Label "Generally speaking, each RH Storage host can support 400 client connections."
E94. Label "OCP aggregated logging stack (EFK), the OCP metrics stack runs on the OCP Infrastructure node."

Relationships:
R1. Line from E43 to E76
R2. Line from E44 to E76
R3. Serving from E57 to E43
R4. Serving from E58 to E44
R5. Serving from E63 to E44
R6. Flow from E63 to E67
R7. Flow from E63 to E68
R8. Line from E68 to E77
R9. Line from E32 to E90
R10. Line from E33 to E90
R11. Line from E66 to E91
R12. Serving from E47 to E58
R13. Serving from E60 to E68
R14. Serving from E60 to E67
R15. Serving from E60 to E59
R16. Serving from E60 to E47
R17. Line from E60 to E84
R18. Line from E23 to E27
R19. Serving from E54 to E40
R20. Serving from E62 to E40
R21. Flow from E62 to E72
R22. Flow from E62 to E73
R23. Serving from E53 to E39
R24. Serving from E42 to E54
R25. Line from E42 to E26
R26. Line from E42 to E92
R27. Line from E42 to E93
R28. Serving from E56 to E72
R29. Serving from E56 to E73
R30. Serving from E56 to E42
R31. Serving from E56 to E55
R32. Line from E41 to E75
R33. Line from E55 to E75
R34. Line from E69 to E86
R35. Serving from E51 to E36
R36. Serving from E61 to E36
R37. Flow from E61 to E69
R38. Flow from E61 to E70
R39. Serving from E50 to E35
R40. Serving from E38 to E51
R41. Serving from E52 to E38
R42. Serving from E52 to E69
R43. Serving from E52 to E70
R44. Serving from E52 to E49
R45. Flow from E20 to E35
R46. Flow from E20 to E39
R47. Line from E20 to E12
R48. Flow from E20 to E43
R49. Flow from E19 to E63
R50. Flow from E19 to E61
R51. Flow from E19 to E62
R52. Line from E19 to E12
R53. Flow from E21 to E43
R54. Flow from E21 to E35
R55. Flow from E21 to E39
R56. Line from E21 to E12
R57. Line from E2 to E20
R58. Line from E2 to E19
R59. Line from E2 to E23
R60. Line from E12 to E22
R61. Line from E79 to E87
R62. Flow from E22 to E46
R63. Flow from E22 to E37
R64. Flow from E22 to E41
R65. Line from E6 to E13
R66. Line from E6 to E4
R67. Line from E25 to E39
R68. Line from E13 to E30
R69. Line from E13 to E5
R70. Line from E94 to E44
R71. Line from E94 to E36
R72. Line from E94 to E40
