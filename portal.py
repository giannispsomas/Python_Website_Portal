"""Open predefined groups of websites in the default browser.

Usage:
    python website_automator.py <set_name>           open one set in new tabs
    python website_automator.py <set_name> window    open one set in a new window
    python website_automator.py all                  open every set
    python website_automator.py random               open one random set

Run without arguments to list the available sets.
"""

import sys          # gives access to sys.argv (the command-line words) and sys.exit()
import webbrowser   # opens URLs in the default browser
import random       # used to pick a random set

# ---------------------------------------------------------------------------
# DATA
# ---------------------------------------------------------------------------
# A dictionary that maps each set name (the key) to a LIST of URLs (the value).
#
#   key         value
#   "work"  ->  ["https://google.com/"]
#
# Each value is a list, even with one URL, so a set can hold several URLs
# later without changing any other code.
#
# Keys are lowercase because the program lowercases whatever the user types
# before looking it up, so "Chess", "CHESS" and "chess" all match "chess".
SET_URLS = {
    "work": ["https://google.com/"],
    "personal": ["https://youtube.com/"],
    "chess": ["https://lichess.org/"],
    "insta": ["https://instagram.com/"]
}


# ---------------------------------------------------------------------------
# FUNCTIONS THAT OPEN PAGES
# ---------------------------------------------------------------------------
# These functions do nothing on their own. They only run when main() calls
# them by name, e.g. open_all(new_window).

def open_webpages(urls, new_wind):
    """Open every URL in the list `urls`.

    urls     -- a list of URL strings, e.g. ["https://lichess.org/"]
    new_wind -- True  -> ask the browser for a new window
                False -> open a new tab
    """
    # Go through the list one URL at a time.
    for url in urls:
        if new_wind:
            # Asks for a new window. On Windows the browser usually
            # ignores this and opens a tab anyway.
            webbrowser.open_new(url)
        else:
            webbrowser.open_new_tab(url)


def open_all(new_wind):
    """Open every URL from every set.

    new_wind is not used here directly; it is passed on to open_webpages(),
    which is the function that actually decides tab vs window.
    """
    # SET_URLS.values() gives only the VALUES of the dictionary, i.e. the
    # URL lists: ["https://google.com/"], ["https://youtube.com/"], ...
    # So `url` here is a whole list, not a single URL string.
    for url in SET_URLS.values():
        open_webpages(url, new_wind)


def random_set(new_wind):
    """Pick one set at random and open all of its URLs."""
    # Step 1: collect the set names.
    # Looping over a dictionary directly gives its KEYS, so `url` here is a
    # set name like "work", not a URL. After the loop:
    #   random_list == ["work", "personal", "chess", "insta"]
    random_list = []
    for url in SET_URLS:
        random_list.append(url)

    # Step 2: pick one set name at random, e.g. "chess".
    rand_choice = random.choice(random_list)

    # Step 3: use that name as a key to get its URL list, then open it.
    #   SET_URLS["chess"] -> ["https://lichess.org/"]
    open_webpages(SET_URLS[rand_choice], new_wind)


# ---------------------------------------------------------------------------
# MAIN: READ THE COMMAND LINE AND DECIDE WHAT TO DO
# ---------------------------------------------------------------------------
def main():
    """Read the set name from the command line and open its websites."""

    # HOW sys.argv WORKS
    # ------------------
    # sys.argv is a LIST of strings: the words typed in the terminal.
    # Python fills it automatically when the script starts.
    #
    #   Command typed                              sys.argv
    #   python website_automator.py                ["website_automator.py"]
    #   python website_automator.py chess          ["website_automator.py", "chess"]
    #   python website_automator.py chess window   ["website_automator.py", "chess", "window"]
    #
    #   sys.argv[0] -> always the script name
    #   sys.argv[1] -> first word after it  (the set name)
    #   sys.argv[2] -> second word after it (optional "window")
    #
    # Reading an index that doesn't exist raises IndexError, so every
    # sys.argv[n] below is read only AFTER checking the list is long enough.

    # --- 1. Was a set name given? ---------------------------------------
    # len(sys.argv) < 2 means the list holds only the script name.
    # Show the options and stop. sys.exit(1) ends the program right here,
    # so nothing below runs. The 1 signals "did not run normally".
    if len(sys.argv) < 2:
        print("Choose one of the below sets!")
        # Looping over the dictionary gives its keys (the set names).
        for url in SET_URLS:
            print(url)
        sys.exit(1)

    # --- 2. Read the set name -------------------------------------------
    # Safe now: the check above guarantees sys.argv[1] exists.
    # .lower() makes "Chess" match the "chess" key.
    set_name = sys.argv[1].lower()

    # --- 3. Read the optional third word: HOW to open -------------------
    # Start with False (tabs). Only switch to True if the user typed
    # "window" or "win". This step only SETS A VALUE; it opens nothing.
    new_window = False
    if len(sys.argv) == 3:              # a third word exists
        set_name2 = sys.argv[2].lower() # safe: we just checked
        if set_name2 == "window" or set_name2 == "win":
            new_window = True

    # --- 4. Open the pages: WHAT to open --------------------------------
    # This is where the functions above are actually called.
    # Exactly one branch runs. new_window (True/False) is handed to
    # whichever function runs, so the tab/window choice reaches
    # open_webpages() in every case.
    if set_name == "all":
        # "all" is a special word, not a key in SET_URLS.
        open_all(new_window)
    elif set_name == "random" or set_name == "rand":
        # "random"/"rand" are special words too.
        random_set(new_window)
    elif set_name not in SET_URLS:
        # `in` on a dictionary checks the KEYS. This branch catches any
        # name that isn't a set, so the program prints a message instead
        # of crashing with a KeyError on SET_URLS[set_name] below.
        print("Not available set! Choose one of the below sets!")
        for url in SET_URLS:
            print(url)
    else:
        # A valid set name: look up its URL list and open it.
        #   SET_URLS["chess"] -> ["https://lichess.org/"]
        urls = SET_URLS[set_name]
        open_webpages(urls, new_window)


# ---------------------------------------------------------------------------
# ENTRY POINT
# ---------------------------------------------------------------------------
# __name__ is "__main__" only when this file is run directly
# (python website_automator.py ...). If another file imports it, __name__
# is the module name instead, so main() doesn't run automatically.
if __name__ == "__main__":
    main()