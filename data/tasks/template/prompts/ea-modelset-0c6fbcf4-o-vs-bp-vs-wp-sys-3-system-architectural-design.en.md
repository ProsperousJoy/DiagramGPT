Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 20 relationships.
Title: O. vs. BP. vs. WP. - SYS.3 System Architectural Design

Elements:
E1. BusinessProcess "SYS.3.BP1 Develop system architectural design"
E2. BusinessProcess "SYS.3.BP2 Allocate system requirements"
E3. BusinessProcess "SYS.3.BP3 Define interfaces of system elements"
E4. BusinessProcess "SYS.3.BP4 Describe dynamic behavior"
E5. BusinessProcess "SYS.3.BP5 Evaluate alternative system architectures"
E6. BusinessProcess "SYS.3.BP6 Establish bidirectional traceability"
E7. BusinessProcess "SYS.3.BP7 Ensure consistency"
E8. BusinessProcess "SYS.3.BP8 Communicate agreed system architectural design"
E9. Outcome "SYS.3.O.1 A system architectural design is defined that identifies the elements ofthe system"
E10. Outcome "SYS.3.O.2 The system requirements are allocated to the elements of the system"
E11. Outcome "SYS.3.O.3 The interfaces of each system element are defined"
E12. Outcome "SYS.3.O.4 The dynamic behavior of the system elements is defined"
E13. Outcome "SYS.3.O.5 Consistency and bidirectional traceability are established between system requirements and system architectural design"
E14. Outcome "SYS.3.O.6 The system architectural design is agreed and communicated to allaffected parties"
E15. BusinessObject "04-06 System architectural design"
E16. BusinessObject "13-04 Communication Record"
E17. BusinessObject "13-19 Review Record"
E18. BusinessObject "13-22 Traceability record"
E19. BusinessObject "17-08 Interface requirements specification"
E20. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process SYS.3 System Architectural Design Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E21. Label "Overview - SYS.3 System Architectural Design"
E22. Label "Overview - Process Reference Model"

Relationships:
R1. Realization from E3 to E11
R2. Realization from E2 to E10
R3. Realization from E5 to E9
R4. Realization from E4 to E12
R5. Realization from E1 to E9
R6. Realization from E6 to E13
R7. Realization from E7 to E9
R8. Realization from E7 to E10
R9. Realization from E7 to E13
R10. Realization from E7 to E14
R11. Realization from E8 to E14
R12. Realization from E15 to E9
R13. Realization from E15 to E10
R14. Realization from E15 to E11
R15. Realization from E15 to E12
R16. Realization from E15 to E13
R17. Realization from E16 to E14
R18. Realization from E17 to E13
R19. Realization from E18 to E13
R20. Realization from E19 to E11
