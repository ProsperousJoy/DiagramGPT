Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 9 relationships.
Title: Overview - MAN.3 Project Management

Elements:
E1. Outcome "MAN.3.O.1 The scope of the work for the project is defined"
E2. Outcome "MAN.3.O.2 The feasibility of achieving the goals of the project with available resources and constraints is evaluated"
E3. Outcome "MAN.3.O.3 The activities and resources necessary to complete the work are sizedand estimated"
E4. Outcome "MAN.3.O.4 Interfaces within the project, and with other projects and organizational units, are identified and monitored"
E5. Outcome "MAN.3.O.5 Plans for the execution of the project are developed, implemented andmaintained"
E6. Outcome "MAN.3.O.6 Progress of the project is monitored and reported"
E7. Outcome "MAN.3.O.7 Corrective action is taken when project goals are not achieved, andrecurrence of problems identified in the project is prevented."
E8. BusinessFunction "MAN.3 Project Management"
E9. BusinessObject "08-12 Project Plan"
E10. BusinessProcess "MAN.3.BP1 Define the scope of work" (inside E8)
E11. Label "This view describes MAN.3 Project Management Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E12. BusinessObject "13-04 Communication Record"
E13. BusinessProcess "MAN.3.BP2 Define project life cycle" (inside E8)
E14. BusinessObject "13-16 Change Request"
E15. BusinessProcess "MAN.3.BP3 Evaluate feasibility of the project" (inside E8)
E16. BusinessObject "13-19 Review Record"
E17. BusinessProcess "MAN.3.BP4 Define, monitor and adjust project activities" (inside E8)
E18. BusinessProcess "MAN.3.BP5 Define, monitor and adjust project estimates andresources" (inside E8)
E19. BusinessObject "14-02 Corrective Action Register"
E20. Label "O. vs. BP. vs. WP. - MAN.3 Project Management"
E21. BusinessProcess "MAN.3.BP6 Ensure required skills, knowledge, and experience" (inside E8)
E22. BusinessObject "14-06 Schedule"
E23. Label "Overview - Process Reference Model"
E24. BusinessProcess "MAN.3.BP7 Identify, monitor and adjust project interfaces and agreed commitments" (inside E8)
E25. BusinessObject "14-09 Work Breakdown Structure"
E26. BusinessProcess "MAN.3.BP8 Define, monitor and adjust project schedule" (inside E8)
E27. BusinessObject "14-50 Stakeholder Groups List"
E28. BusinessProcess "MAN.3.BP9 Ensure consistency" (inside E8)
E29. BusinessObject "15-06 Project Status Report"
E30. BusinessProcess "MAN.3.BP10 Review and report progress of the project" (inside E8)

Relationships:
R1. Access with accessType=Write from E8 to E9
R2. Access with accessType=Write from E8 to E12
R3. Access with accessType=Write from E8 to E14
R4. Access with accessType=Write from E8 to E16
R5. Access with accessType=Write from E8 to E19
R6. Access with accessType=Write from E8 to E22
R7. Access with accessType=Write from E8 to E25
R8. Access with accessType=Write from E8 to E27
R9. Access with accessType=Write from E8 to E29
