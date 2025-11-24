import json, os

PATH = "data/stats.json"

default = {
    "total": 0,
    "sentiment": {"positive":0, "neutral":0, "negative":0},
    "psychotypes": {},
    "topics": {}
}

def load_stats():
    if not os.path.exists(PATH):
        return default.copy()
    return json.load(open(PATH, "r", encoding="utf-8"))

def save_stats(st):
    os.makedirs("data", exist_ok=True)
    json.dump(st, open(PATH,"w",encoding="utf-8"), ensure_ascii=False, indent=2)

def add_record(sentiment, psychotype, topics):

    st = load_stats()
    st["total"] += 1

    st["sentiment"][sentiment] += 1

    st["psychotypes"][psychotype] = st["psychotypes"].get(psychotype,0)+1

    for t in topics:
        st["topics"][t] = st["topics"].get(t,0)+1

    save_stats(st)


def get_stats():
    return load_stats()
