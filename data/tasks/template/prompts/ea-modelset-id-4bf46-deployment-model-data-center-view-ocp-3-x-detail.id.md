Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 94 elemen dan 72 hubungan.
Judul: Deployment Model: Data Center View OCP 3.x Detail

Elemen:
E1. Label "Cloud Native Architecture based off of Red Hat OpenShift AWS Reference Architecture. The toplogy used in this architecture consists of a single Red Hat OpenShift instance deployed in a single region with master and infrastructure nodes spread across 3 availability zones for resilience. When in disaster recovery, the master's node data (script), external certificates (scripts), AWS objects (scripts), storage (RH Storage) needs to be exported to another region. Red Hat Cloudforms and Red Hat Ansible automation scripts can help with cold or warm DR."
E2. Label "Public IPs are assigned to restricted to key entry points."
E3. Label "All OCP master, OCP infrastructure and OCP application nodes have network connectivity between each other."
E4. Label "DR is constantly receiving storage and installation/patch media to help meet RPO of 1 hour and RTO of 4 hours."
E5. Container "Remote Data Center"
E6. Container "Disaster Data Center"
E7. Node "Red Hat Satellite Server" (di dalam E5)
E8. Node "Red Hat Container Ready Storage Node DR1" (di dalam E6)
E9. Node "Red Hat Container Ready Storage Node DR2" (di dalam E6)
E10. Node "Red Hat Satellite Capsule Node DR" (di dalam E6)
E11. Label "Red Hat Satellite agents and Insights agents installed on all RHEL based hosts."
E12. Label "Implemented by AWS ELB."
E13. Label "VPN connection between remote data center and AWS."
E14. Node "Red Hat Container Ready Storage Node DR3" (di dalam E6)
E15. Node "Ansible Tower Node DR1" (di dalam E6)
E16. Node "Ansible Tower Database Node DR1" (di dalam E6)
E17. Container "AWS Availaiblity Zone A"
E18. Container "AWS Availability Zone B"
E19. Node "OCP Router Load Balancer (*.app.domain.com)"
E20. Node "OCP External Load Balancer (master.domain.com)"
E21. Node "OCP Internal Load Balancer (master-internal.domain.com)"
E22. Node "Ansible Tower Load Balancer"
E23. Device "Bastion Host" (di dalam E17)
E24. Device "Bastion Host 2" (di dalam E18)
E25. Label "OCP master nodes are replicas of each other and are synced via peer to peer."
E26. Label "Storage instances are m4.2xlarge (8 vCPU, 32gb mem) on RHEL."
E27. Label "Bastion is t2.micro (1 vCPU, 1gb mem) on RHEL."
E28. Container "AWS Availability Zone A"
E29. Container "AWS Availability Zone B"
E30. Container "AWS Availability Zone C"
E31. Container "Container as a Service" (di dalam E28)
E32. Container "Virtual Machines Hosting" (di dalam E28)
E33. Container "Management" (di dalam E28)
E34. Container "Storage" (di dalam E28)
E35. Node "OCP Master Node 2" (di dalam E29)
E36. Node "OCP Infra Node 2" (di dalam E29)
E37. Node "Ansible Tower (active) Node 2" (di dalam E29)
E38. Node "Red Hat Container Ready Storage Node 2" (di dalam E29)
E39. Node "OCP Master Node 3" (di dalam E30)
E40. Node "OCP Infra Node 3" (di dalam E30)
E41. Node "Ansible Tower (active) Node 3" (di dalam E30)
E42. Node "Red Hat Container Ready Storage Node 3" (di dalam E30)
E43. Node "OCP Master Node 1" (di dalam E31)
E44. Node "OCP Infra Node 1" (di dalam E31)
E45. Node "Virtual Machine Node A1" (di dalam E32)
E46. Node "Ansible Tower (active) Node 1" (di dalam E33)
E47. Node "Red Hat Container Ready Storage Node 1" (di dalam E34)
E48. Node "Virtual Machine Node A2" (di dalam E32)
E49. Node "Ansible Tower Database (passive) in Zone B" (di dalam E29)
E50. TechnologyFunction "Kubernetes API Pod 2" (di dalam E29)
E51. TechnologyFunction "Container Registry Pod 2" (di dalam E29)
E52. TechnologyService "Container Persistent Volume, Block and Object Storage for Zone B" (di dalam E29)
E53. TechnologyFunction "Kubernetes API Pod 3" (di dalam E30)
E54. TechnologyFunction "Container Registry Pod 3" (di dalam E30)
E55. Node "Ansible Tower Database (passive) in Zone C" (di dalam E30)
E56. TechnologyService "Container Persistent Volume, Block and Object Storage for Zone C" (di dalam E30)
E57. TechnologyFunction "Kubernetes API Pod 1" (di dalam E31)
E58. TechnologyFunction "Container Registry Pod 1" (di dalam E31)
E59. Node "Ansible Tower Database (active) in Zone A" (di dalam E33)
E60. TechnologyService "Container Persistent Volume, Block and Object Storage for Zone A" (di dalam E34)
E61. TechnologyFunction "Router Pod 2" (di dalam E29)
E62. TechnologyFunction "Router Pod 3" (di dalam E30)
E63. TechnologyFunction "Router Pod 1" (di dalam E31)
E64. Node "Red Hat Satellite Capsule Node 2" (di dalam E29)
E65. Node "Red Hat Satellite Capsule Node 3" (di dalam E30)
E66. Node "Red Hat Satellite Capsule Node 1" (di dalam E33)
E67. Node "OCP Application Node A1" (di dalam E31)
E68. Node "OCP Application Node A2" (di dalam E31)
E69. Node "OCP Application Node B1" (di dalam E29)
E70. Node "OCP Application Node B2" (di dalam E29)
E71. Node "Virtual Machine Node B1" (di dalam E29)
E72. Node "OCP Application Node C1" (di dalam E30)
E73. Node "OCP Application Node C2" (di dalam E30)
E74. Node "Virtual Machine Node C1" (di dalam E30)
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

Hubungan:
R1. Line dari E43 ke E76
R2. Line dari E44 ke E76
R3. Serving dari E57 ke E43
R4. Serving dari E58 ke E44
R5. Serving dari E63 ke E44
R6. Flow dari E63 ke E67
R7. Flow dari E63 ke E68
R8. Line dari E68 ke E77
R9. Line dari E32 ke E90
R10. Line dari E33 ke E90
R11. Line dari E66 ke E91
R12. Serving dari E47 ke E58
R13. Serving dari E60 ke E68
R14. Serving dari E60 ke E67
R15. Serving dari E60 ke E59
R16. Serving dari E60 ke E47
R17. Line dari E60 ke E84
R18. Line dari E23 ke E27
R19. Serving dari E54 ke E40
R20. Serving dari E62 ke E40
R21. Flow dari E62 ke E72
R22. Flow dari E62 ke E73
R23. Serving dari E53 ke E39
R24. Serving dari E42 ke E54
R25. Line dari E42 ke E26
R26. Line dari E42 ke E92
R27. Line dari E42 ke E93
R28. Serving dari E56 ke E72
R29. Serving dari E56 ke E73
R30. Serving dari E56 ke E42
R31. Serving dari E56 ke E55
R32. Line dari E41 ke E75
R33. Line dari E55 ke E75
R34. Line dari E69 ke E86
R35. Serving dari E51 ke E36
R36. Serving dari E61 ke E36
R37. Flow dari E61 ke E69
R38. Flow dari E61 ke E70
R39. Serving dari E50 ke E35
R40. Serving dari E38 ke E51
R41. Serving dari E52 ke E38
R42. Serving dari E52 ke E69
R43. Serving dari E52 ke E70
R44. Serving dari E52 ke E49
R45. Flow dari E20 ke E35
R46. Flow dari E20 ke E39
R47. Line dari E20 ke E12
R48. Flow dari E20 ke E43
R49. Flow dari E19 ke E63
R50. Flow dari E19 ke E61
R51. Flow dari E19 ke E62
R52. Line dari E19 ke E12
R53. Flow dari E21 ke E43
R54. Flow dari E21 ke E35
R55. Flow dari E21 ke E39
R56. Line dari E21 ke E12
R57. Line dari E2 ke E20
R58. Line dari E2 ke E19
R59. Line dari E2 ke E23
R60. Line dari E12 ke E22
R61. Line dari E79 ke E87
R62. Flow dari E22 ke E46
R63. Flow dari E22 ke E37
R64. Flow dari E22 ke E41
R65. Line dari E6 ke E13
R66. Line dari E6 ke E4
R67. Line dari E25 ke E39
R68. Line dari E13 ke E30
R69. Line dari E13 ke E5
R70. Line dari E94 ke E44
R71. Line dari E94 ke E36
R72. Line dari E94 ke E40
