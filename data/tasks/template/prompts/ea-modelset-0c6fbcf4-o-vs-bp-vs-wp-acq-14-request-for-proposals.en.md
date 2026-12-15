Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 15 relationships.
Title: O. vs. BP. vs. WP. - ACQ.14 Request for Proposals

Elements:
E1. BusinessProcess "ACQ.14.BP1 Define rules for CFP / ITT"
E2. BusinessProcess "ACQ.14.BP2 Assemble requirements"
E3. BusinessProcess "ACQ.14.BP3 Establish terms and conditions for CFP / ITT"
E4. BusinessProcess "ACQ.14.BP4 Define financial terms"
E5. BusinessProcess "ACQ.14.BP5 Define project terms"
E6. BusinessProcess "ACQ.14.BP6 Define technical terms"
E7. BusinessProcess "ACQ.14.BP7 Identify relevant regulations"
E8. BusinessProcess "ACQ.14.BP8 Prepare and issue a CFP / ITT"
E9. Outcome "ACQ.14.O.1 Rules are defined for proposal/tender invitation and evaluation which comply with the acquisition policy and strategy"
E10. Outcome "ACQ.14.O.2 The baseline technical and non-technical requirements are assembled to accompany the CFP / ITT"
E11. Outcome "ACQ.14.O.3 The agreement (contractual) terms of reference and conditions for CFP / ITT are established"
E12. Outcome "ACQ.14.O.4 RThe financial terms of reference for costs and payments for CFP / ITT are defined"
E13. Outcome "ACQ.14.O.5 The project terms of reference for CFP / ITT are defined"
E14. Outcome "ACQ.14.O.6 The technical terms of reference for CFP / ITT are defined"
E15. Outcome "ACQ.14.O.7 A CFP / ITT is prepared and issued in accordance with acquisition policies and which complies with relevant national, international andregulatory laws, requirements, and policies"
E16. BusinessObject "02-01 Commitment/agreement"
E17. BusinessObject "12-01 Request for proposal"
E18. BusinessObject "17-00 Requirement specification"
E19. BusinessObject "19-11 Validation strategy"
E20. Label "This view answers the following questions: - If I implement and deploy the Base Practice (BP) ***, how can I verify if I did it properly? What outcomes shall be achieved? - If I implement and demploy the Outcome Work Product ***, how can I verify if I did it properly? What outcomes shall be achieved? Scope of this view - Outcomes, Base Practices and their relations for ASPICE process ACQ.14 Request for Proposals Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi"
E21. Label "Overview - ACQ.14 Request for Proposals"
E22. Label "Overview - Process Reference Model"

Relationships:
R1. Realization from E16 to E11
R2. Realization from E17 to E15
R3. Realization from E18 to E10
R4. Realization from E18 to E12
R5. Realization from E18 to E13
R6. Realization from E18 to E14
R7. Realization from E19 to E9
R8. Realization from E1 to E9
R9. Realization from E7 to E15
R10. Realization from E4 to E12
R11. Realization from E5 to E13
R12. Realization from E2 to E10
R13. Realization from E6 to E14
R14. Realization from E3 to E11
R15. Realization from E8 to E15
