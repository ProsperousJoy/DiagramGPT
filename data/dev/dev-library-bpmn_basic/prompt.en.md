Perpustakaan Daerah Mekar Jaya is a small public library in a district town in Indonesia. People join as members with a card, and each member may borrow up to three books for fourteen days. Librarians work at the front desk, and a membership that has lapsed must be renewed at the desk before any loan.

Create a BPMN process diagram of the borrowing procedure at the front desk.

The process starts when a member arrives at the desk ("Member at desk"). The librarian first does "Scan member card", and then makes a decision "Card valid?". If the card is valid, the "yes" branch goes straight to an unlabelled merge point where the two paths come together. If the card is not valid, the "no" branch goes to the task "Renew membership", and from there the flow also continues to that same merge point. From the merge point the flow moves on to "Scan book barcode", and after that to "Print due date slip". The process ends with the end event "Book borrowed".
