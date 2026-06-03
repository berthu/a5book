# a5book

A minimal PDF booklet imposition tool.

Takes a portrait PDF and produces a landscape PDF laid out for booklet printing. After printing double-sided (short-edge flip) and cutting each sheet in half, the pages read in the original sequential order.

## Usage

```bash
venv/bin/python impose.py input.pdf output.pdf
```

## Example

For an 8-page input PDF, the output pages are ordered as:

| Output page | Left | Right |
|-------------|------|-------|
| 1 (front)   | 1    | 3     |
| 2 (back)    | 4    | 2     |
| 3 (front)   | 5    | 7     |
| 4 (back)    | 8    | 6     |

Print with **flip on short edge**, then cut vertically down the middle of each landscape sheet.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install pypdf
```

## Test

```bash
venv/bin/python make_test.py test.pdf 8
venv/bin/python impose.py test.pdf out.pdf
```

## Requirements

- Python 3
- [pypdf](https://pypi.org/project/pypdf/)
