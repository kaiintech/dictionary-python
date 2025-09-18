# Python Dictionary

A simple Python program that retrieves word definitions, parts of speech, and example sentences directly in the terminal. Enter any English word to explore its meaning, or type 'q' to quit.

---

## Features

- Look up English word definitions in real time  
- Displays part of speech (noun, verb, adjective, etc.)  
- Provides example sentences when available  
- Lightweight and runs in the terminal/console  
- Type 'q' anytime to exit  

---

## How to Run

1. Clone or download the repository:
```

git clone [https://github.com/kaiintech/dictionary-python.git](https://github.com/kaiintech/dictionary-python.git)

```

2. Navigate into the project folder:
```

cd dictionary-python

```

3. Ensure Python 3 is installed  

4. Install the required dependency:
```

pip install requests

```

5. Run the program:
```

python dictionary.py

```

6. Usage:
- Enter a word to view its definitions  
- Type 'q' and press Enter to quit  

---

## Example

```

>> Welcome to the Python Dictionary. Type "q" to quit <<

Enter a word: philosophy

Definitions for 'philosophy':

Part of speech: noun
  1. The love of wisdom.
  2. An academic discipline that seeks truth through reasoning rather than empiricism.
     Example: Philosophy is often divided into five major branches: logic, metaphysics, epistemology, ethics and aesthetics.
  3. A comprehensive system of belief.
  4. A view or outlook regarding fundamental principles underlying some domain.
     Example: a philosophy of government;   a philosophy of education
  5. A general principle (usually moral).
  6. A broader branch of (non-applied) science.
  7. A calm and thoughtful demeanor; calmness of temper.

Part of speech: verb
  1. To philosophize.

Part of speech: noun
  1. The size of type between long primer and pica, standardized as 11 point.

```

---

## API

This project uses the free [DictionaryAPI.dev](https://dictionaryapi.dev/) service to fetch definitions.
