import numpy as np
import pandas as pd

from newsrobust.clean import DISGUISES, add_dateline, book, disguise, full, restore_punctuation
from newsrobust.data import random_split, remove_repeats, time_split
from newsrobust.features import NAMES, style_matrix


def test_book_removes_only_the_dateline():
    body = "The White House said on Friday (Reuters) it would talk."
    assert book("WEST PALM BEACH, Fla./WASHINGTON (Reuters) - " + body) == body
    assert book(body) == body


def test_full_makes_both_apostrophe_forms_equal():
    assert full("It’s Trump’s plan, he didn’t say.") == full("It s Trump s plan, he didn t say") \
        == "it trump plan he say"


def test_full_removes_sources_and_links_but_keeps_the_story():
    text = "The senator lost 12 votes. Read more: Daily Mail. Via Reuters https://t.co/x pic.twitter.com/ab @user"
    out = full(text).split()
    assert out[:4] == ["the", "senator", "lost", "votes"]
    assert not {"reuters", "https", "twitter", "user", "mail"} & set(out)


def test_full_removes_broken_links_and_author_footers():
    text = ("CANBERRA (AP) — He won the vote. https:  .  pic. twitter. com Follow Breitbart News on Twitter for more. "
            "Follow Trent Baker on Twitter @Magnifi She will follow the rules.")
    assert full(text) == "canberra he won the vote for more she will follow the rules"


def article(i, words=60):
    rng = np.random.default_rng(i)
    return " ".join("".join(rng.choice(list("abcdefgh"), 6)) for _ in range(words))


def frame(n=100):
    return pd.DataFrame({"title": "", "text": [article(i) for i in range(n)], "label": [i % 2 for i in range(n)],
                         "source": "", "date": pd.date_range("2016-02-01", periods=n, freq="8D"),
                         "data": ["a" if i < 60 else "b" for i in range(n)]})


def test_repeats_across_corpora_and_conflicts_are_removed():
    d = frame(10)
    copy = d.iloc[[0]].assign(data="b", text="LONDON (Reuters) - " + d.text[0].upper() + "!")
    clash = d.iloc[[1]].assign(label=1 - d.label[1])
    short = d.iloc[[2]].assign(text="too short")
    out = remove_repeats(pd.concat([d, copy, clash, short], ignore_index=True))
    assert sorted(out.text) == sorted(d.text.drop(1))
    assert (out.data == "a").all()


def test_random_split_is_stratified_and_seeded():
    d = frame()
    s = random_split(d, 0)
    assert (s == random_split(d, 0)).all() and (s != random_split(d, 1)).any()
    assert s.value_counts().to_dict() == {"train": 60, "valid": 20, "test": 20}
    assert d.label[s == "test"].groupby(d.data).mean().eq(.5).all()


def test_time_split_never_trains_on_the_future():
    d = frame()
    s = time_split(d)
    assert d.date[s == "train"].max() < d.date[s == "valid"].min() < d.date[s == "test"].min()


def test_style_ignores_word_choice():
    a, b = style_matrix(["Big dogs ran! Why?", "Red foxes sat! Who?"])
    f = dict(zip(NAMES, a))
    assert f["words"] == 4 and f["exclamations"] == .25 and f["sentence_length"] == 2
    assert a[NAMES.index("capitals")] > 0 and len(a) == len(b) == len(NAMES)


def test_disguise_disappears_after_full_cleaning():
    text = 'Trump s aide said "never again" on Monday! Williams s son left.'
    assert disguise(text).startswith("WASHINGTON (Reuters) - Trump’s aide said “never again”")
    assert full(disguise(text)) == full(text)


def test_the_two_parts_of_the_disguise_are_separate_and_add_up():
    text = 'Trump s aide said "never again" on Monday!'
    assert add_dateline(text) == "WASHINGTON (Reuters) - " + text
    assert restore_punctuation(text) == "Trump’s aide said “never again” on Monday."
    assert add_dateline(restore_punctuation(text)) == disguise(text)
    assert set(DISGUISES) == {"disguised_fake_caught", "dateline_only_fake_caught", "punctuation_only_fake_caught"}
