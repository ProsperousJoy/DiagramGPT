Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 2 relationships.
Title: Projects and Deliverables

Elements:
E1. Deliverable "New Hardware Configuration"
E2. Deliverable "Integrated Back-Office Suite"
E3. WorkPackage "Project: Back Office System Integration"
E4. WorkPackage "Work package: Hardware Upgrade" (inside E3)
E5. WorkPackage "Work package: Software Modification" (inside E3)
E6. WorkPackage "Work package: Phasing Out Legacy" (inside E3)

Relationships:
R1. Realization from E4 to E1
R2. Realization from E5 to E2
