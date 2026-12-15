Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 5 relationships.
Title: 001 Class Design

Elements:
E1. ApplicationComponent "Your Application Here"
E2. ApplicationComponent "GroundUpDB"
E3. Label "User Stories [Software developer using GroundUpDB]:- [Who] As a software developer using GroundUpDB [What] I'd like to #include files as I do with other projects [Value] To make learning how to use GroundUpDB in C++ easier [Who] As a software developer using GroundUpDB [What] I need to scope my imports to namespaces [Value] In order to avoid collisions in class and type names [Who] As a software developer using GroundUpDB [What] I want to use an updated DB library without recompiling [Value] To minimise disruption to my application's users"
E4. ApplicationComponent "Database"
E5. DataObject "Key-Value Pair"
E6. DataObject "File System"

Relationships:
R1. Composition from E6 to E5
R2. Serving from E4 to E2
R3. Access with accessType=Write from E4 to E6
R4. Access with accessType=Write from E4 to E5
R5. Serving from E2 to E1
