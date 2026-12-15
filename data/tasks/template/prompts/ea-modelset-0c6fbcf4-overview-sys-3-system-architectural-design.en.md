Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 5 relationships.
Title: Overview - SYS.3 System Architectural Design

Elements:
E1. Outcome "SYS.3.O.1 A system architectural design is defined that identifies the elements ofthe system"
E2. Outcome "SYS.3.O.2 The system requirements are allocated to the elements of the system"
E3. Outcome "SYS.3.O.3 The interfaces of each system element are defined"
E4. Outcome "SYS.3.O.4 The dynamic behavior of the system elements is defined"
E5. Outcome "SYS.3.O.5 Consistency and bidirectional traceability are established between system requirements and system architectural design"
E6. Outcome "SYS.3.O.6 The system architectural design is agreed and communicated to allaffected parties"
E7. BusinessFunction "SYS.3 System Architectural Design"
E8. BusinessObject "04-06 System architectural design"
E9. Label "This view describes SYS.3 System Architectural Design Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E10. BusinessProcess "SYS.3.BP1 Develop system architectural design" (inside E7)
E11. BusinessObject "13-04 Communication Record"
E12. BusinessProcess "SYS.3.BP2 Allocate system requirements" (inside E7)
E13. BusinessObject "13-19 Review Record"
E14. BusinessProcess "SYS.3.BP3 Define interfaces of system elements" (inside E7)
E15. BusinessObject "13-22 Traceability record"
E16. BusinessProcess "SYS.3.BP4 Describe dynamic behavior" (inside E7)
E17. BusinessObject "17-08 Interface requirements specification"
E18. BusinessProcess "SYS.3.BP5 Evaluate alternative system architectures" (inside E7)
E19. Label "O. vs. BP. vs. WP. - SYS.3 System Architectural Design"
E20. BusinessProcess "SYS.3.BP6 Establish bidirectional traceability" (inside E7)
E21. Label "Overview - Process Reference Model"
E22. BusinessProcess "SYS.3.BP7 Ensure consistency" (inside E7)
E23. BusinessProcess "SYS.3.BP8 Communicate agreed system architectural design" (inside E7)

Relationships:
R1. Access with accessType=Write from E7 to E8
R2. Access with accessType=Write from E7 to E11
R3. Access with accessType=Write from E7 to E13
R4. Access with accessType=Write from E7 to E15
R5. Access with accessType=Write from E7 to E17
