Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: Generated View for Solidity Kernel

Elements:
E1. ApplicationComponent "Solidity Kernel"
E2. ApplicationComponent "Contract Module"
E3. ApplicationComponent "Factory Module"
E4. ApplicationComponent "Staking Module"
E5. ApplicationComponent "OpenZeppelin Library"

Relationships:
R1. Composition from E1 to E4
R2. Composition from E1 to E2
R3. Composition from E1 to E3
R4. Specialization from E5 to E1
