Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 12 relationships.
Title: SOGNO Simulation Detailed

Elements:
E1. DataObject "CGMES-SSH"
E2. ApplicationFunction "CIM-CGMES-Import"
E3. DataObject "CGMES-SV"
E4. DataObject "Network Model"
E5. ApplicationFunction "Power Flow Analysis"
E6. ApplicationFunction "Dynamic simulation"
E7. DataObject "Dynamic simulation result ?"
E8. DataObject "State variables"
E9. DataObject "CGMES-TP"
E10. DataObject "CGMES-EQ"
E11. ApplicationComponent "SOGNO"
E12. ApplicationComponent "DPsim" (inside E11)
E13. ApplicationComponent "CIMpy/CIM++" (inside E11)

Relationships:
R1. Access with accessType=Write from E6 to E7
R2. Access with accessType=Read from E6 to E8
R3. Realization from E12 to E6
R4. Realization from E12 to E5
R5. Access with accessType=Write from E5 to E8
R6. Access with accessType=Read from E5 to E4
R7. Access with accessType=Read from E2 to E1
R8. Access with accessType=Read from E2 to E3
R9. Access with accessType=Read from E2 to E9
R10. Access with accessType=Read from E2 to E10
R11. Access with accessType=Write from E2 to E4
R12. Realization from E13 to E2
