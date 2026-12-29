# Learn

**Learn** is a collection of Python scripts I created to help me study and practise different subjects. Its main purpose is to make learning vocabulary and concepts easier through interactive quizzes.

The repository currently supports French, English, German, Esperanto, Latin and Ancient Greek vocabulary, as well as concepts from history, geography and biology. It also includes separate tools for practising English irregular verbs and typing Greek characters.

<hr>

**Example of using Overhoring.py:**

<img src="overhoring-example.gif"><br>

<hr>

## Project structure

```text
Learn/
│
├── Dicts/
│   └── Mistakes/
│
├── Bijvoegen.py
├── Overhoring.py
├── Overhoring_praten.py
├── OudGrieks_typen.py
└── Irregular_verbs_En.py
```

## Future plans

<details>
<summary>Click here to expand feature list</summary>


- [ ] Create a script to generate PDF flashcards from vocabulary dictionaries.
</details>

## Scripts

### Bijvoegen.py

This script allows me to add new vocabulary or concepts to the `Dicts` folder.

Entries are entered in the following format:

```text
example = Dutch word
French word = example
```

The script converts these entries into a Python dictionary and saves it in a `.txt` file.

For example:

```python
{
    'example': 'Dutch word',
    'French word': 'example'
}
```

### Overhoring.py

This is the main quiz script.

It allows me to practise the vocabulary and concepts stored in the `Dicts` folder. The user selects a dictionary, and the script reads its contents and converts them into a Python dictionary.

The script determines which language or subject a dictionary belongs to by checking the last two characters of its filename. Each language or subject has its own abbreviation.

It also keeps track of mistakes made during a session, allowing them to be practised again later.

### Overhoring_praten.py

This script works similarly to Overhoring.py, but uses espeak-ng to read aloud everything it displays in the terminal.

### OudGrieks_typen.py

This script makes it easier to type Ancient Greek characters using a regular keyboard.

It uses the Python `keyboard` library to detect keyboard input and replace certain characters with their corresponding Greek letters.

For example, typing `a` replaces it with the Greek letter alpha (α). The replacement happens almost instantly, making it barely noticeable.

### Irregular_verbs_En.py

A separate script for practising English irregular verbs.

For school, I have to learn 101 irregular verbs, including their base form, past simple and past participle.

I kept this separate from `Overhoring.py` because irregular verbs require a different data structure and a different type of exercise. The main quiz script wasn't designed for this.

## Dictionaries

The `Dicts` folder contains the dictionaries used by `Overhoring.py`.

Each `.txt` file contains a text representation of a Python dictionary that stores vocabulary or concepts.

For example:

```python
{
    'example': 'Dutch word',
    'French word': 'example'
}
```

### Mistakes

The `Mistakes` subfolder stores mistakes from previous quiz sessions.

These are saved as `.txt` files containing Python lists. `Overhoring.py` can use these files to test previously missed answers again.

## Requirements

The scripts require Python 3.

Some scripts require additional dependencies:

- `OudGrieks_typen.py`: Python `keyboard` library (`pip install keyboard`).
- `Overhoring_praten.py`: `espeak-ng`, which must be installed separately on your system.
