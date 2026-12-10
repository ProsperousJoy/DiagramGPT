Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 5 relationships.
Title: Overview - SWE.3 Software Detailed Design and Unit Construction

Elements:
E1. Outcome "SWE.3.O.1 A detailed design is developed that describes software units"
E2. Outcome "SWE.3.O.2 Interfaces of each software unit are defined"
E3. Outcome "SWE.3.O.3 The dynamic behavior of the software units is defined"
E4. Outcome "SWE.3.O.4 Consistency and bidirectional traceability are established between software requirements and software units; and consistency and bidirectional traceability are established between software architectural design and software detailed design; and consistency and bidirectional traceability are established between software detailed design and software units"
E5. Outcome "SWE.3.O.5 The software detailed design and the relationship to the software architectural design is agreed and communicated to all affected parties"
E6. Outcome "SWE.3.O.6 Software units defined by the software detailed design are produced"
E7. BusinessFunction "SWE.3 Software Detailed Design and Unit Construction"
E8. BusinessObject "04-05 Software detailed design"
E9. Label "This view describes SWE.3 Software Detailed Design and Unit Construction Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E10. BusinessProcess "SWE.3.BP1 Develop software detailed design" (inside E7)
E11. BusinessObject "11-05 Software unit"
E12. BusinessProcess "SWE.3.BP2 Define interfaces of software units" (inside E7)
E13. BusinessObject "13-04 Communication Record"
E14. BusinessProcess "SWE.3.BP3 Describe dynamic behavior" (inside E7)
E15. BusinessObject "13-19 Review Record"
E16. BusinessProcess "SWE.3.BP4 Evaluate software detailed design" (inside E7)
E17. BusinessObject "13-22 Traceability record"
E18. BusinessProcess "SWE.3.BP5 Establish bidirectional traceability" (inside E7)
E19. Label "O. vs. BP. vs. WP. - SWE.3 Software Detailed Design and Unit Construction"
E20. BusinessProcess "SWE.3.BP6 Ensure consistency" (inside E7)
E21. Label "Overview - Process Reference Model"
E22. BusinessProcess "SWE.3.BP7 Communicate agreed software detailed design" (inside E7)
E23. BusinessProcess "SWE.3.BP8 Develop software units" (inside E7)

Relationships:
R1. Access with accessType=Write from E7 to E8
R2. Access with accessType=Write from E7 to E11
R3. Access with accessType=Write from E7 to E13
R4. Access with accessType=Write from E7 to E15
R5. Access with accessType=Write from E7 to E17
