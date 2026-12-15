Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 9 relationships.
Title: Overview - REU.2 Reuse Program Management

Elements:
E1. Outcome "REU.2.O.1 The reuse strategy, including its purpose, scope, goals and objectives, is defined"
E2. Outcome "REU.2.O.2 Each domain is assessed to determine its reuse potential"
E3. Outcome "REU.2.O.3 The domains in which to investigate reuse opportunities, or in which itis intended to practice reuse, are identified"
E4. Outcome "REU.2.O.4 The organization's systematic reuse capability is assessed"
E5. Outcome "REU.2.O.5 Reuse proposals are evaluated to ensure the reuse product is suitablefor the proposed application"
E6. Outcome "REU.2.O.6 Reuse is implemented according to the reuse strategy"
E7. Outcome "REU.2.O.7 Feedback, communication, and notification mechanisms areestablished, that operate between affected parties"
E8. Outcome "REU.2.O.8 The reuse program is monitored and evaluated"
E9. Label "This view describes REU.2 Reuse Program Management Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E10. BusinessFunction "REU.2 Reuse Program Management"
E11. BusinessObject "04-02 Domain architecture"
E12. BusinessProcess "REU.2.BP1 Define organizational reuse strategy" (inside E10)
E13. BusinessObject "04-03 Domain model"
E14. BusinessProcess "REU.2.BP2 Identify domains for potential reuse" (inside E10)
E15. BusinessObject "08-17 Reuse plan"
E16. BusinessProcess "REU.2.BP3 Assess domains for potential reuse" (inside E10)
E17. BusinessObject "09-03 Reuse policy"
E18. BusinessProcess "REU.2.BP4 Assess reuse maturity" (inside E10)
E19. BusinessObject "12-03 Reuse proposal"
E20. Label "O. vs. BP. vs. WP. - REU.2 Reuse Program Management"
E21. BusinessProcess "REU.2.BP5 Evaluate reuse proposals" (inside E10)
E22. BusinessObject "13-04 Communication Record"
E23. Label "Overview - Process Reference Model"
E24. BusinessProcess "REU.2.BP6 Implement the reuse program" (inside E10)
E25. BusinessObject "15-07 Reuse evaluation report"
E26. BusinessProcess "REU.2.BP7 Get feedback from reuse" (inside E10)
E27. BusinessObject "15-13 Assessment/audit report"
E28. BusinessProcess "REU.2.BP8 Monitor reuse" (inside E10)
E29. BusinessObject "19-05 Reuse strategy"

Relationships:
R1. Access with accessType=Write from E10 to E11
R2. Access with accessType=Write from E10 to E13
R3. Access with accessType=Write from E10 to E15
R4. Access with accessType=Write from E10 to E17
R5. Access with accessType=Write from E10 to E19
R6. Access with accessType=Write from E10 to E22
R7. Access with accessType=Write from E10 to E25
R8. Access with accessType=Write from E10 to E27
R9. Access with accessType=Write from E10 to E29
