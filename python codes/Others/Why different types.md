Everything here is like same same but only little different



Why each one exists

- Lists exist for flexibility. When you have a collection of items that grows, shrinks, or needs to be sorted; <br>like a shopping cart or a queue of tasks. A list is the standard choice.

- Tuples exist for safety and performance. Because tuples cannot be modified after creation (immutable), they protect data from accidental changes. They also use slightly less memory than lists and can be used as keys inside a dictionary.
- Dictionaries exist for speed and clarity. Searching a massive list for a specific item requires Python to check items one by one. A dictionary uses a "hash table" under the hood, allowing it to jump straight to a value using its unique key (like finding a phone number by a person's name) in near-instant time.
- Sets exist for uniqueness and math. Like dictionaries, sets use hash tables. This makes checking if an item exists in a set (if item in my_set:) vastly faster than checking a list, while automatically discarding any duplicate entries.