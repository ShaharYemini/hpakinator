import pickle
from random import choice
from time import sleep

from pygame import mixer
from add_win import get_questions
from game import load_data, dump_data
from random_add import load_no_ans

mixer.init()


def questions_num():
    data = load_data()
    ques = get_questions()
    i=0
    for cha in data.keys():
        for q in ques:
            if q not in data[cha].keys():
                i += 1
    no_ans = load_no_ans()
    for lst in no_ans.values():
        i -= len(lst)
    return i


def someone():
    return choice(list(load_data().keys()))


def erase(name):
    data = load_data()
    rem = []
    for n in data.keys():
        if n == name:
            rem.append(n)
        if data[n].get(f"האם הדמות שלך היא {name}?"):
            data[n].pop(f"האם הדמות שלך היא {name}?")
    for r in rem:
        data.pop(r)

    dump_data(data)


def remove_question_keyword(keyword):
    d = load_data()
    for v, k in d.items():
        for q in k:
            if keyword in q:
                k.pop(q)
                break
        else:
            print(v)
    dump_data(d)


def all_of():
    print("\n".join(sorted(load_data().keys())))


def replace_question(keyword, new):
    d = load_data()
    for v, k in d.items():
        for q in k:
            if keyword in q:
                ans = d[v][q]
                k.pop(q)
                k[new] = ans
                break
        else:
            print(v)
    dump_data(d)


def add_finished_question(q, ans):
    with open("finished_questions.txt", "r+b") as f:
        qs = pickle.load(f)
        qs[q] = ans
        pickle.dump(qs, f)

    d = load_data()
    for c, qs in d.items():
        if q not in qs.keys():
            qs[q] = ans


