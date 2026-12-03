# Proposal and Quotation Assistant

A quotation assistant that can only use the packages and prices you approved.

Build a quotation from approved packages and quantities. Unknown packages are refused.

## Features

- Each line is a package id and a quantity.
- The amount is price times quantity.
- An unknown package is rejected.
- A zero quantity is rejected.

## Quick start

```bash
python proposal_quotation_assistant.py
python test_proposal_quotation_assistant.py
```

## Example

```python
from proposal_quotation_assistant import quote
print(quote([{'package':'site','qty':1}], {'site':{'name':'Website','price':2500}})['total'])
```

## How it fits together

The total is the sum of the line amounts. There is no discount rule hidden in the code. Add a package to the dictionary if it should be sellable.

## Limits

This does not send the proposal or take payment. A person still checks the quote before it goes to the customer.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
