Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 10 hubungan.
Judul: Deployment Model: OpenShift 3.x and external database

Elemen:
E1. Container "Self Service User Experience"
E2. Container "AWS Availability Zone A"
E3. Container "OpenShift Cluster" (di dalam E2)
E4. Container "Couchbase Cluster" (di dalam E2)
E5. BusinessActor "Developer" (di dalam E1)
E6. BusinessProcess "Requests Application environment" (di dalam E1)
E7. BusinessProcess "Application containers provisioned" (di dalam E1)
E8. TechnologyService "OpenShift Application Node 1" (di dalam E3)
E9. TechnologyService "Red Hat Container Native Storage (provides persistent volumes)" (di dalam E3)
E10. BusinessProcess "Database provisioned" (di dalam E1)
E11. BusinessProcess "Application is configured to use Database" (di dalam E1)
E12. BusinessProcess "Developer Uses Environment" (di dalam E1)
E13. TechnologyService "OpenShift Application Node 2" (di dalam E3)
E14. TechnologyService "Couchbase Database" (di dalam E4)
E15. TechnologyService "OpenShift Application Node 3" (di dalam E3)
E16. Label "Developers will use the OpenShift self service dashboard to provision their applications, middleware and databases. At this time, Couchbase provisioning within OpenShift does not exist. This will require development of this integration."
E17. Label "Applications are hosted within an OpenShift Node. When needed, the applications will connect to a remote instance (outside of OpenShift cluster) of Couchbase."
E18. Label "There will be 3X of the above. The OpenShift reference architecture recommends the OpenShift cluster to be spread across 3 physical/virtual data centers for high availability."

Hubungan:
R1. Flow dari E8 ke E14
R2. Flow dari E13 ke E14
R3. Line dari E15 ke E17
R4. Flow dari E15 ke E14
R5. Flow dari E5 ke E6
R6. Flow dari E6 ke E7
R7. Flow dari E7 ke E10
R8. Flow dari E10 ke E11
R9. Flow dari E11 ke E12
R10. Line dari E18 ke E2
