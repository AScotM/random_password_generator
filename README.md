# Password Generator

A small Python 3 password generator using `secrets`. No external dependencies.

```sh
python3 main.py
python3 main.py --length 32 --count 5
python3 main.py --no-symbols --exclude-ambiguous
```

Passwords are sampled uniformly from strings satisfying the enabled character classes. Output is one password per line. Avoid logging generated passwords or exposing them in shared terminals.

License: GPL-3.0-only.
