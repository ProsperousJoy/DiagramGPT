Create a UML class diagram for a digital music store. The store sells individual tracks, keeps a catalogue of artists and albums, and lets customers build playlists.

Each "Artist" can have many "Album" records, and each "Album" is by one "Artist". Each "Track" is on one "Album" and has a name, composer, length in milliseconds, file size and unit price. Each "Track" belongs to one "Genre" and has one "MediaType" (for example an audio file format). Each "Genre" and "MediaType" has a name.

Playlists are linked to tracks through the "PlaylistTrack" association: each "Playlist" holds many "Track" records and each "Track" can be in many "Playlist" records. A "Playlist" has a name.

Each "Invoice" is a sale to one "Customer" and has a date, billing address, billing city and country, and a total. Each "InvoiceLine" is one line of an "Invoice": it refers to one "Invoice" and one "Track", and stores the unit price and quantity.

Each "Customer" has a name, company, address, phone and email. Each "Customer" is looked after by one support "Employee". Each "Employee" has a name, title, birth date, hire date and address, and may report to one other "Employee", who is their manager.
