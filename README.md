# py-password-generator

CLI password generator built on Pythons cryptographically secure `secrets` module.

## Usage

```
python passgen.py                 # one 16-char password
python passgen.py -l 24 -n 5      # five 24-char passwords
python passgen.py --no-symbols    # letters + digits only
```

## What I learned
- why `random` is not safe for secrets
- argparse flags and validation