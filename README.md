# Personal Expense Tracker

This Python menu tracks spending in Omani rials for one session. Exiting the script clears the data. Use fictional expenses for demonstrations.

## Run

With Python 3.9 or newer, open a terminal in this folder and run `python main.py`. No extra packages are required. Alternatively, open the notebook in Jupyter and run the cells in order. The first code cell clears the list. To test the script, run `python -m unittest -v`.

1. Choose 1 and enter lunch, 2.5, food. Repeat for bus, 1, transport.
2. Choose 2 to list both entries. Try 3 with LUN or 4 with Food.
3. Choose 7 to see a total of 3.500 OMR and a highest expense of 2.500 OMR.
4. Choose 5, select record 2, choose field 2 and enter 1.2. The new total is 3.700 OMR.
5. Choose 8 for the last three entries. Choose 6 to remove a record, then confirm with y. Choose 0 at the main menu to exit.

## Data structures

| Structure | Purpose |
|---|---|
| Dictionary | Each expense has description, amount and category keys. |
| Lists | expenses keeps insertion order. category_expenses collects records for one category. |
| Set | categories removes duplicate category names. |
| Strings | strip removes outer whitespace, lower normalizes case, in finds partial matches and join formats categories. |
| Tuple | expense_summary returns total and highest together. |

The menu displays numbers starting at 1. Editing and deleting display the full list again and subtract 1 to obtain the index. The slice `expenses[-3:]` leaves the full list unchanged. Decimal keeps monetary calculations in base ten.

## Version history

The local development history records the merge of expense-summary into main. See the [commit log](docs/commits.txt) and [merged branches](docs/branches.txt) captured before this README commit. These commits were generated with Codex assistance. Document your own contributions separately.

### Team screenshots

Add screenshots of your own Git history and branches here before submission. Use `git log --graph --oneline --decorate --all` and `git branch -v --merged main`.
