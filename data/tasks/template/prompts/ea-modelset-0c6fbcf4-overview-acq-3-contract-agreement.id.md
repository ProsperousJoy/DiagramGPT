Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 5 hubungan.
Judul: Overview - ACQ.3 Contract Agreement

Elemen:
E1. Outcome "ACQ.3.O.1 A contract/agreement is negotiated, reviewed, approved and awardedto the supplier(s)"
E2. Outcome "ACQ.3.O.2 The contract/agreement clearly and unambiguously specifies theexpectations, responsibilities, work products/deliverables and liabilitiesof both the supplier(s) and the acquirer"
E3. Outcome "ACQ.3.O.3 Mechanisms for monitoring the capability and performance of thesupplier(s) and for mitigation of identified risks are reviewed andconsidered for inclusion in the contract conditions"
E4. Outcome "ACQ.3.O.4 Proposers/tenderers are notified of the result of proposal/tenderselection"
E5. BusinessFunction "ACQ.3 Contract Agreement"
E6. BusinessObject "02-00 Contract"
E7. Label "This view describes ACQ.3 Contract Agreement Process, its outputs and outcomes Relation of Outcomes to Outputs and Base Practices is out of scope of this view. See respective "O. vs. BP. vs. WP." view for these details. Latest version and docs can be found here: https://github.com/alef1986/ASPICE-Archi Source of information for this view is Automotive SPICE Standards v.3.1 (http://www.automotivespice.com/fileadmin/software-download/AutomotiveSPICE_PAM_31.pdf)"
E8. BusinessProcess "ACQ.3.BP1 Negotiate the contract/agreement" (di dalam E5)
E9. BusinessObject "02-01 Commitment/agreement"
E10. BusinessProcess "ACQ.3.BP2 Specify rights and duties" (di dalam E5)
E11. BusinessObject "13-04 Communication Record"
E12. BusinessProcess "ACQ.3.BP3 Review contract/agreement for supplier capability monitoring" (di dalam E5)
E13. BusinessObject "13-05 Contract review record"
E14. BusinessProcess "ACQ.3.BP4: Review contract/agreement for risk mitigation actions" (di dalam E5)
E15. BusinessObject "13-09 Meeting support record"
E16. BusinessProcess "ACQ.3.BP5: Approve contract/agreement" (di dalam E5)
E17. Label "O. vs. BP. vs. WP. - ACQ.3 Contract Agreement"
E18. BusinessProcess "ACQ.3.BP6 Award contract/agreement" (di dalam E5)
E19. Label "Overview - Process Reference Model"
E20. BusinessProcess "ACQ.3.BP7 Communicate result to tenderers" (di dalam E5)

Hubungan:
R1. Access dengan accessType=Write dari E5 ke E6
R2. Access dengan accessType=Write dari E5 ke E9
R3. Access dengan accessType=Write dari E5 ke E11
R4. Access dengan accessType=Write dari E5 ke E13
R5. Access dengan accessType=Write dari E5 ke E15
