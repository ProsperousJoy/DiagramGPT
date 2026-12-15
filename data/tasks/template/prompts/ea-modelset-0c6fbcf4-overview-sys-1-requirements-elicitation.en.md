Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 7 relationships.
Title: Overview - SYS.1 Requirements Elicitation

Elements:
E1. Outcome "SYS.1.O.1 Continuing communication with the stakeholder is established"
E2. Outcome "SYS.1.O.2 Agreed stakeholder requirements are defined and baselined"
E3. Outcome "SYS.1.O.3 A change mechanism is established to evaluate and incorporatechanges to stakeholder requirements into the baselined requirementsbased on changing stakeholder needs"
E4. Outcome "SYS.1.O.4 A mechanism is established for continuous monitoring of stakeholderneeds"
E5. Outcome "SYS.1.O.5 A mechanism is established for ensuring that customers can easilydetermine the status and disposition of their requests"
E6. Outcome "SYS.1.O.6 Changes arising from changing technology and stakeholder needs areidentified, the associated risks assessed and their impact managed"
E7. BusinessFunction "SYS.1 Requirements Elicitation"
E8. BusinessObject "08-19 Risk management plan"
E9. Label "This view describes SYS.1 Requirements Elicitation Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E10. BusinessProcess "SYS.1.BP1 Obtain stakeholder requirements and requests" (inside E7)
E11. BusinessObject "08-20 Risk mitigation plan"
E12. BusinessProcess "SYS.1.BP2 Understand stakeholder expectations" (inside E7)
E13. BusinessObject "13-04 Communication Record"
E14. BusinessProcess "SYS.1.BP3 Agree on requirements" (inside E7)
E15. BusinessObject "13-19 Review Record"
E16. BusinessProcess "SYS.1.BP4 Establish stakeholder requirements baseline" (inside E7)
E17. BusinessObject "13-21 Change control record"
E18. BusinessProcess "SYS.1.BP5 Manage stakeholder requirements changes" (inside E7)
E19. Label "O. vs. BP. vs. WP. - SYS.1 Requirements Elicitation"
E20. BusinessObject "15-01 Analysis report"
E21. BusinessProcess "SYS.1.BP6 Establish customer-supplier query communication mechanism" (inside E7)
E22. Label "Overview - Process Reference Model"
E23. BusinessObject "17-03 Customer requirements"

Relationships:
R1. Access with accessType=Write from E7 to E8
R2. Access with accessType=Write from E7 to E11
R3. Access with accessType=Write from E7 to E13
R4. Access with accessType=Write from E7 to E15
R5. Access with accessType=Write from E7 to E17
R6. Access with accessType=Write from E7 to E20
R7. Access with accessType=Write from E7 to E23
