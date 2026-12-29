"""Check the raw files for overlap and labelling errors: python -m scripts.audit"""
import json
from pathlib import Path

from newsrobust.data import load


def main():
    d = load("data")
    text = {k: g.set_index("label")["text"] for k, g in d[d["text"] != ""].groupby("data")}
    wel, isot, mc = text["welfake_rest"], text["isot"], text["mcintire"]
    inside = set(wel)
    out = {"share of ISOT articles found in WELFake": isot.isin(inside).mean(),
           "share of McIntire articles found in WELFake": mc.isin(inside).mean(),
           "share of ISOT fake articles labelled 1 in WELFake":
               float((wel[wel.isin(set(isot[1]) - set(isot[0]))].index == 1).mean()),
           "repeated texts within ISOT": int(isot.duplicated().sum()),
           "PolitiFact fake and real files identical":
               Path("data/fnn/PolitiFact_fake_news_content.csv").read_bytes()
               == Path("data/fnn/PolitiFact_real_news_content.csv").read_bytes()}
    if Path("data/bsd/fake.csv").exists():
        import pandas as pd
        crawl = set(pd.read_csv("data/bsd/fake.csv")["text"].fillna("").str.strip())
        rest = wel[~wel.isin(set(isot) | set(mc))]
        out["share of McIntire fake articles from the BS Detector crawl"] = mc[1].isin(crawl).mean()
        out["share of the other WELFake fake articles from that crawl"] = rest[1].isin(crawl).mean()
    Path("results/audit.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
