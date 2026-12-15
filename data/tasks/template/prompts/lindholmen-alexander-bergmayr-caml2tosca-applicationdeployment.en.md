Draw the following UML diagram in UML XMI. It has 5 elements and 4 relationships.
Title: ApplicationDeployment

Elements:
E1. InstanceSpecification "PHPApplication"
E2. InstanceSpecification "ApachePHPModule"
E3. InstanceSpecification "ApacheWebServer"
E4. Slot (no label) (inside E3)
E5. InstanceSpecification "Ubuntu-13_10-Server"

Relationships:
R1. Dependency from E1 to E2
R2. Deployment from E3 to E1
R3. Deployment from E3 to E2
R4. Deployment from E5 to E3
