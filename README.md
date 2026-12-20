# Python_Website_Portal

A small command-line script that opens predefined groups of websites in your default browser.

## Requirements

Python 3. No extra packages (it uses only `sys`, `webbrowser` and `random` from the standard library).

## Usage

```
python portal.py <set_name>           open one set in new tabs
python portal.py <set_name> window    open one set in a new window
python portal.py all                  open every set
python portal.py random               open one random set
```

Run `python portal.py` with no arguments to list the available sets. Set names are not case-sensitive.

## Sets

| Set        | Website                 |
|------------|-------------------------|
| `work`     | https://google.com/     |
| `personal` | https://youtube.com/    |
| `chess`    | https://lichess.org/    |
| `insta`    | https://instagram.com/  |

To add or change a set, edit the `SET_URLS` dictionary at the top of `portal.py`. Each set holds a list of URLs, so one set can open several sites.

## Notes

- `window` can also be written as `win`, and `random` as `rand`.
- On Windows the browser usually opens a tab even when a new window is requested.
