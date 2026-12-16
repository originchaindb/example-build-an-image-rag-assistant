"""Search bundled pictures in OriginChainDB. Use a separate development database."""
import sys
from originchain import Client
from model import embed_image, embed_text
from run import HOME, TABLE, read_sample


def picture(key):
    return HOME / "images" / (key + ".png")


with Client.from_env() as db:
    rows = {row["id"]: row for row in read_sample()}
    for key in rows:
        vector = embed_image(picture(key))
        db.vector.put(TABLE, key, vector, {"file": key + ".png"})

    def search(query):
        found = db.vector.search(TABLE, query, k=len(rows), metric="cosine")
        hits = [(hit.id, round(hit.score, 5)) for hit in found if hit.id in rows]
        if not hits:
            raise RuntimeError("No samples found. Check the vector index.")
        print("Ranked image matches", hits)
        return [key for key, _ in hits]

    from model import draft
    key = sys.argv[1] if len(sys.argv)>1 else "Arc"
    if key not in rows:
        raise SystemExit("Unknown lamp code")
    hits = search(embed_image(picture(key)))
    source = hits[0]
    evidence = db.sql.run(f"SELECT caption FROM {TABLE} WHERE id = $1", [source]).rows
    if not evidence or "shelf" not in evidence[0]["caption"].lower():
        print("No shelf evidence.")
    else:
        caption = evidence[0]["caption"]
        answer = draft("Which shelf is the lamp on?", caption)
        print("Source", source, caption)
        print("Draft for review", answer)
        if caption.split()[-1] not in answer.lower().split():
            print("Check the shelf number. Use the source text instead.")
