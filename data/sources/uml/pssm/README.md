# PSSM — Precise Semantics of UML State Machines, test suite

- `files/papyrus-moka/`: Papyrus model of the PSSM test suite (`PSSM_TestSuite.uml` = UML in XMI, `.notation` = diagrams, `.di`),
  from Eclipse Papyrus Moka (https://eclipse.googlesource.com/papyrus/org.eclipse.papyrus-moka, commit
  3988e59d304e9c7e1e3573a9ad021b46a288d311, 2024-06-20), plugin `org.eclipse.papyrus.moka.pssm/resources/tests/`.
  215 diagrams with layout: 113 state machine, 93 activity, 9 class. Licence: EPL 2.0 (plugin about.html).
- `files/omg/PSSM_TestSuite.xmi`: the OMG's machine-readable test suite, https://www.omg.org/spec/PSSM/20181101/PSSM_TestSuite.xmi
  (111 state machines, 439 states, 732 transitions; no diagram geometry). OMG terms.
