Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 5 relationships.
Title: Overview - SWE.2 Software Architectural Design

Elements:
E1. Outcome "SWE.2.O.1 A software architectural design is defined that identifies the elementsof the software"
E2. Outcome "SWE.2.O.2 The software requirements are allocated to the elements of thesoftware"
E3. Outcome "SWE.2.O.3 The interfaces of each software element are defined"
E4. Outcome "SWE.2.O.4 The dynamic behavior and resource consumption objectives of thesoftware elements are defined"
E5. Outcome "SWE.2.O.5 Consistency and bidirectional traceability are established betweensoftware requirements and software architectural design"
E6. Outcome "SWE.2.O.6 The software architectural design is agreed and communicated to allaffected parties"
E7. BusinessObject "04-04 Software architectural design"
E8. Label "This view describes SWE.2 Software Architectural Design Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E9. BusinessFunction "SWE.2 Software Architectural Design"
E10. BusinessProcess "SWE.2.BP1 Develop software architectural design" (inside E9)
E11. BusinessObject "13-04 Communication Record"
E12. BusinessProcess "SWE.2.BP2 Allocate software requirements" (inside E9)
E13. BusinessObject "13-19 Review Record"
E14. BusinessProcess "SWE.2.BP3 Define interfaces of software elements" (inside E9)
E15. BusinessObject "13-22 Traceability record"
E16. BusinessProcess "SWE.2.BP4 Describe dynamic behavior" (inside E9)
E17. BusinessObject "17-08 Interface requirements specification"
E18. BusinessProcess "SWE.2.BP5 Define resource consumption objectives" (inside E9)
E19. Label "O. vs. BP. vs. WP. - SWE.2 Software Architectural Design"
E20. BusinessProcess "SWE.2.BP6 Evaluate alternative software architectures" (inside E9)
E21. Label "Overview - Process Reference Model"
E22. BusinessProcess "SWE.2.BP7 Establish bidirectional traceability" (inside E9)
E23. BusinessProcess "SWE.2.BP8 Ensure consistency" (inside E9)
E24. BusinessProcess "SWE.2.BP9 Communicate agreed software architectural design" (inside E9)

Relationships:
R1. Access with accessType=Write from E9 to E7
R2. Access with accessType=Write from E9 to E11
R3. Access with accessType=Write from E9 to E13
R4. Access with accessType=Write from E9 to E15
R5. Access with accessType=Write from E9 to E17
