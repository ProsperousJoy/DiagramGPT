# Public library (perpustakaan)

Perpustakaan Daerah Mekar Jaya is a small public library in a district town in Indonesia. It has one main building and a branch in a nearby village, together holding around twelve thousand books. People join as members with a card, and each member may borrow up to three books for fourteen days. Librarians work at the front desk: they scan the member card, check that the membership is still valid, scan the barcode of each book copy and print a slip showing the due date. A membership that has lapsed must be renewed at the desk before any loan.

The library keeps one record per title (Book) and one record per physical copy (BookCopy), because several copies of a popular title may exist. Every book has an author and belongs to a category such as fiction, children or regional history. Members can reserve a title that is out on loan; the reservation is held for three days once a copy comes back. When a copy is returned late, the librarian charges a small daily fine, and the loan record carries a status (active, returned, overdue). A copy that has not come back after sixty days is written off as lost.

The diagrams for this domain cover the borrowing procedure at the desk, the data model of the catalogue and loans, and the life cycle of a single book copy.
