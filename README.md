# Airwallex Transaction Detective Challenge

This project contains a Python skeleton using the `uv` package and project manager.

To get started:

1. Install `uv` using https://docs.astral.sh/uv/getting-started/installation

   - Mac users: you probably already have `brew` installed - just run `brew install uv`

2. Run `uv run starter.py` in the terminal! This will set up the Python virtual environment,
   install the libraries needed for this challenge, and start your transaction handler.

3. Configure your editor to use the virtual environment that `uv` created for you in step 2.

   - For VSCode users, open an editor tab for `starter.py`, click the Python version on the right
     side of the bottom status bar, then choose the Python interpreter located at `.venv/...`.

4. Have fun!~ Edit your Python file and restart it after you've made changes.

   - For VSCode users, you can use the Run button in the top right after doing step 3 successfully.

## Change your display name

After entering your participant credentials in `starter.py`, run:

```bash
uv run rename.py "Team Alpha"
```

This changes the name shown for your participant account. It does not change the username used to log in.

## Appendix

### Airwallex BINs

A card bin is the 6 digit prefix of a card’s PAN. Airwallex has a number of card BINs which are used when issued
to customers.

New bins are added frequently, so treat any bins outside of the ones listed in `sdk.py` as an undocumented SME
customer.

### Country codes

All countries and their country code are listed in `sdk.py`. You can assume you will not encounter any country not
listed here.

### Currencies

All of the currencies a transaction can have are listed in `sdk.py`. You can assume you will not encounter
any currency not listed here.

Currency conversion data and helpers are available in `sdk.py`.

### Merchant category codes

See [What are merchant category codes?](https://www.airwallex.com/global/blog/what-are-merchant-category-codes) for more details.

## Config screenshots

Status bar:

![status bar](docs/img/venv-1.png)

Virtual environment picker:

![virtual environment picker](docs/img/venv-2.png)
