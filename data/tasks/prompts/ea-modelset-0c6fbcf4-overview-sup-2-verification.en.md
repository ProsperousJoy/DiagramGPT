Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 6 relationships.
Title: Overview - SUP.2 Verification

Elements:
E1. Outcome "SUP.2.O.1 A verification strategy is developed, implemented and maintained"
E2. Outcome "SUP.2.O.2 Criteria for verification of all required work products are identified"
E3. Outcome "SUP.2.O.3 Required verification activities are performed"
E4. Outcome "SUP.2.O.4 Defects are identified, recorded and tracked"
E5. Outcome "SUP.2.O.5 Results of the verification activities are made available to the customer and other involved parties"
E6. BusinessFunction "SUP.2 Verification"
E7. BusinessObject "13-04 Communication Record"
E8. Label "This view describes SUP.2 Verification Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E9. BusinessProcess "SUP.2.BP1 Develop a verification strategy" (inside E6)
E10. BusinessObject "13-07 Problem record"
E11. BusinessProcess "SUP.2.BP2 Develop criteria for verification" (inside E6)
E12. BusinessObject "13-25 Verification results"
E13. BusinessProcess "SUP.2.BP3 Conduct verification" (inside E6)
E14. BusinessObject "14-02 Corrective Action Register"
E15. BusinessProcess "SUP.2.BP4 Determine and track actions for verification results" (inside E6)
E16. BusinessObject "18-07 Quality criteria"
E17. BusinessProcess "SUP.2.BP5 Report verification results" (inside E6)
E18. Label "O. vs. BP. vs. WP. - SUP.2 Verification"
E19. BusinessObject "19-10 Verification strategy"
E20. Label "Overview - Process Reference Model"

Relationships:
R1. Access with accessType=Write from E6 to E7
R2. Access with accessType=Write from E6 to E10
R3. Access with accessType=Write from E6 to E12
R4. Access with accessType=Write from E6 to E14
R5. Access with accessType=Write from E6 to E16
R6. Access with accessType=Write from E6 to E19
