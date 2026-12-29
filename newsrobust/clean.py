"""Three levels of cleaning. Each removes more of what marks the source and not the story."""
import re

DATELINE = re.compile(r"^.{0,120}?\(Reuters\)\s*-\s*", re.S)
URL = re.compile(r"(https?:?\s*//?\S*|www\.\S+|pic\.\s*twitter\.\S+|\S+\.com\b\S*|@\w+)", re.I)
# phrases that name the publisher, the agency or the page layout
SOURCE = re.compile(
    r"\b(thomson reuters|reuters|21st century wire|21wire|getty( images)?|featured image[^.]{0,80}|"
    r"image via[^.]{0,60}|photo by[^.]{0,60}|screen ?(shot|capture)|read more[^.]{0,80}|via:? \w+|"
    r"breitbart|new york times|nytimes|washington post|cnn|fox news|associated press|"
    r"daily caller|advertisement|share this|subscribe|click here|follow us|"
    r"follow [^.]{0,60} on (twitter|facebook)|reach (him|her) (directly )?at[^.]{0,40})\b", re.I)
# Links and agency marks whose dots were lost ("pic. twitter. com", "https:  ."), and page layout words
LAYOUT = set("twitter facebook http https www com pic ap afp siriusxm snip bretibart breitbartnews".split())
# In ISOT the apostrophe is lost in one class only ("Williams  son", "it s"), so what follows an
# apostrophe is dropped in both.
FRAGMENTS = set("s t d m re ve ll don didn doesn isn wasn aren weren wouldn couldn shouldn hasn "
                "haven hadn ain".split())


def book(text):
    """The cleaning proposed with the data set exercise: only the Reuters dateline goes."""
    return DATELINE.sub("", text)


def full(text):
    """Lower-case words only: no publisher names, links, punctuation, digits or broken apostrophes."""
    text = SOURCE.sub(" ", URL.sub(" ", book(text)))
    words = re.sub(r"[^a-z]+", " ", text.lower()).split()
    return " ".join(w for w in words if len(w) > 1 and w not in FRAGMENTS and w not in LAYOUT)


LEVELS = {"raw": lambda t: t, "dateline": book, "full": full}


def disguise(text):
    """Dress an article as a Reuters report without touching its story."""
    text = re.sub(r"(\w) s ", r"\1’s ", text)
    text = re.sub(r'"([^"]*)"', r"“\1”", text).replace("!", ".")
    return "WASHINGTON (Reuters) - " + text
