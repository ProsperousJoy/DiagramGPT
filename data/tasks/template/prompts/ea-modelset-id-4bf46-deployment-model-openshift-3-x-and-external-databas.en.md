Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 10 relationships.
Title: Deployment Model: OpenShift 3.x and external database

Elements:
E1. Container "Self Service User Experience"
E2. Container "AWS Availability Zone A"
E3. Container "OpenShift Cluster" (inside E2)
E4. Container "Couchbase Cluster" (inside E2)
E5. BusinessActor "Developer" (inside E1)
E6. BusinessProcess "Requests Application environment" (inside E1)
E7. BusinessProcess "Application containers provisioned" (inside E1)
E8. TechnologyService "OpenShift Application Node 1" (inside E3)
E9. TechnologyService "Red Hat Container Native Storage (provides persistent volumes)" (inside E3)
E10. BusinessProcess "Database provisioned" (inside E1)
E11. BusinessProcess "Application is configured to use Database" (inside E1)
E12. BusinessProcess "Developer Uses Environment" (inside E1)
E13. TechnologyService "OpenShift Application Node 2" (inside E3)
E14. TechnologyService "Couchbase Database" (inside E4)
E15. TechnologyService "OpenShift Application Node 3" (inside E3)
E16. Label "Developers will use the OpenShift self service dashboard to provision their applications, middleware and databases. At this time, Couchbase provisioning within OpenShift does not exist. This will require development of this integration."
E17. Label "Applications are hosted within an OpenShift Node. When needed, the applications will connect to a remote instance (outside of OpenShift cluster) of Couchbase."
E18. Label "There will be 3X of the above. The OpenShift reference architecture recommends the OpenShift cluster to be spread across 3 physical/virtual data centers for high availability."

Relationships:
R1. Flow from E8 to E14
R2. Flow from E13 to E14
R3. Line from E15 to E17
R4. Flow from E15 to E14
R5. Flow from E5 to E6
R6. Flow from E6 to E7
R7. Flow from E7 to E10
R8. Flow from E10 to E11
R9. Flow from E11 to E12
R10. Line from E18 to E2
