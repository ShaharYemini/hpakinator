import pickle

from game import load_data, dump_data


def add_inf(cha, que, ans):
    if "הדמות שלך" in que and que.startswith("האם") and cha != "":
        data = load_data()
        if cha in data.keys():
            data[cha][que] = ans
        else:
            for c in data.keys():
                data[c][f"האם הדמות שלך היא {cha}?"] = False
            data[cha] = {que: ans, f"האם הדמות שלך היא {cha}?": True}
            data[cha].update({f"האם הדמות שלך היא {c}?": False if c != cha else True for c in data.keys()})

            with open("finished_questions.txt", "rb") as f:
                qs = pickle.load(f)
                for q, ans in qs.items():
                    data[cha][q] = ans
        dump_data(data)
