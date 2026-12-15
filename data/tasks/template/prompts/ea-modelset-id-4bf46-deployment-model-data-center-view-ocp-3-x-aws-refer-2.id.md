Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 36 elemen dan 27 hubungan.
Judul: Deployment Model: Data Center View OCP 3.x AWS Reference Architecture

Elemen:
E1. Label "Red Hat OpenShift AWS Reference Architecture. The toplogy used in the reference architecture consists of a single Red Hat OpenShift instance deployed in a single region with master and infrastructure nodes spread across 3 availability zones for resilience. When in disaster recovery, the master's node data (script), nfs (AWS EFS), block (AWS EBS) and object storage (AWS S3) needs to be exported to another region. Red Hat Cloudforms and Red Hat Ansible automation scripts can help with cold or warm DR."
E2. Label "Public IPs are assigned to restricted to key entry points."
E3. Label "All master, infrastructure and application nodes have network connectivity between each other."
E4. Device "Bastion Host"
E5. Node "OCP External Load Balancer (master.domain.com)"
E6. Node "OCP Router Load Balancer (*.app.domain.com)"
E7. Label "Master Nodes are replicas of each other and are synced via peer to peer."
E8. Node "OCP Internal Load Balancer (master-internal.domain.com)"
E9. Container "AWS Availability Zone A"
E10. Container "AWS Availability Zone B"
E11. Container "AWS Availability Zone C"
E12. Node "OCP Master Node 1" (di dalam E9)
E13. Node "OCP Infra Node 1" (di dalam E9)
E14. Node "OCP Application Node A1" (di dalam E9)
E15. Node "RH Storage App Node 4" (di dalam E9)
E16. Node "OCP Master Node 2" (di dalam E10)
E17. Node "OCP Infra Node 2" (di dalam E10)
E18. Node "OCP Application Node B1" (di dalam E10)
E19. Node "OCP Master Node 3" (di dalam E11)
E20. Node "OCP Infra Node 3" (di dalam E11)
E21. Node "OCP Application Node C1" (di dalam E11)
E22. Node "OCP Application Node A2" (di dalam E9)
E23. Node "Node 5" (di dalam E9)
E24. Node "OCP Application Node B2" (di dalam E10)
E25. Node "OCP Application Node C2" (di dalam E11)
E26. Node "Storage 2 (File, Block, Object)" (di dalam E9)
E27. Node "Application Node A3..." (di dalam E9)
E28. Node "Node 6" (di dalam E9)
E29. Node "Application Node B3" (di dalam E10)
E30. Node "Application Node C3" (di dalam E11)
E31. Label "The OCP Metrics and Logging (EFK) feature requires containers to be deployed on block storage. Fault tolerant logging requires 3 containers. In this topology, it would be 3 containers across 3 AWS AZs. Metrics and Logging is nosted on the Infrastructure node."
E32. Label "AWS S3 storage is used to store container images."
E33. TechnologyService "AWS S3 Storage"
E34. TechnologyService "AWS EFS Storage"
E35. TechnologyService "AWS EBS Storage"
E36. Label "AWS EFS is used to provide container persistent volumes."

Hubungan:
R1. Flow dari E5 ke E16
R2. Flow dari E5 ke E19
R3. Flow dari E5 ke E12
R4. Flow dari E8 ke E12
R5. Flow dari E8 ke E16
R6. Flow dari E8 ke E19
R7. Line dari E2 ke E5
R8. Line dari E2 ke E6
R9. Line dari E2 ke E4
R10. Serving dari E33 ke E17
R11. Serving dari E33 ke E20
R12. Serving dari E33 ke E13
R13. Line dari E33 ke E32
R14. Serving dari E34 ke E14
R15. Serving dari E34 ke E22
R16. Serving dari E34 ke E27
R17. Serving dari E34 ke E29
R18. Serving dari E34 ke E24
R19. Serving dari E34 ke E18
R20. Serving dari E34 ke E21
R21. Serving dari E34 ke E25
R22. Serving dari E34 ke E30
R23. Line dari E34 ke E36
R24. Line dari E31 ke E35
R25. Line dari E31 ke E20
R26. Line dari E31 ke E17
R27. Line dari E31 ke E13
