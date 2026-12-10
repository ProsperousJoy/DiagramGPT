Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 5 hubungan.
Judul: 001 Class Design

Elemen:
E1. ApplicationComponent "Your Application Here"
E2. ApplicationComponent "GroundUpDB"
E3. Label "User Stories [Software developer using GroundUpDB]:- [Who] As a software developer using GroundUpDB [What] I'd like to #include files as I do with other projects [Value] To make learning how to use GroundUpDB in C++ easier [Who] As a software developer using GroundUpDB [What] I need to scope my imports to namespaces [Value] In order to avoid collisions in class and type names [Who] As a software developer using GroundUpDB [What] I want to use an updated DB library without recompiling [Value] To minimise disruption to my application's users"
E4. ApplicationComponent "Database"
E5. DataObject "Key-Value Pair"
E6. DataObject "File System"

Hubungan:
R1. Composition dari E6 ke E5
R2. Serving dari E4 ke E2
R3. Access dengan accessType=Write dari E4 ke E6
R4. Access dengan accessType=Write dari E4 ke E5
R5. Serving dari E2 ke E1
