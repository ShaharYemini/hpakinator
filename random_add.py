import pickle
from random import choice
from tkinter import *
import tkinter.font as tkFont
from tkinter.font import Font

from add_win import get_questions
from game import load_data
from backhand import add_inf


def load_no_ans():
    with open("no answer.txt", "rb") as f:
        loaded = pickle.load(f)
        f.close()
    return loaded


def dump_no_ans(data):
    with open("no answer.txt", "wb") as f:
        pickle.dump(data, f)
        f.close()


def question_with_no_ans(name, no_ans):
    with open("information.txt", "rb") as f:
        loaded = pickle.load(f)
        f.close()

    ques = get_questions()
    for q in ques:
        if loaded[name].get(q) is None:
            if name in no_ans.keys():
                if q in no_ans[name]:
                    continue
            return q
    return None


def get_character(no_ans):
    data = load_data()
    keys = list(data.keys())
    # ההחלפה לfor מאפשרת שאלות מסודרות לפי אנשים אך עולה בזמן ביצוע
    #for name in keys:
    while True:
        name = choice(keys)
        if question_with_no_ans(name, no_ans):
            return name
        else:
            keys.remove(name)
        if len(keys) == 0:
            break
    raise Exception("Add more questions and characters! We have all of the information we need!")


def rand_add(addwin):

    addwin.title("Harry Potter Akinator")
    addwin.config(background="white")
    addwin.geometry('500x350')

    bigfont = tkFont.Font(family="Helvetica", size=20)
    addwin.option_add("*TCombobox*Listbox*Font", bigfont)

    cha_label = Label(addwin)
    cha_label.config(font=("Courier", 30, "bold"))
    cha_label.config(background="white")
    cha_label.pack()

    no_ans = load_no_ans()
    que = Message(addwin)
    que.config(font=("Courier", 20), width=400, justify="center")
    que.config(background="white")
    que.pack()

    def change():
        character = get_character(no_ans)
        question = question_with_no_ans(character, no_ans)
        cha_label.config(text=character)
        que.config(text=question)

    def ans_dont_know():
        character = cha_label.cget("text")
        question = que.cget("text")
        if character in no_ans.keys():
            no_ans[character].append(question)
        else:
            no_ans[character] = [question]
        dump_no_ans(no_ans)
        change()

    def ans_yes():
        add_inf(cha_label.cget("text"), que.cget("text"), True)
        change()

    def ans_no():
        add_inf(cha_label.cget("text"), que.cget("text"), False)
        change()

    yes_btn = Button(addwin, text="   כן   ", command=ans_yes)
    yes_btn.config(font=("Courier", 30))
    yes_btn.pack(side="right")

    no_btn = Button(addwin, text="   לא   ", command=ans_no)
    no_btn.config(font=("Courier", 30))
    no_btn.pack(side="left")

    dont_know = Button(addwin, text="?", command=ans_dont_know)
    dont_know.config(font=("Courier", 30))
    dont_know.pack(side="bottom")



    change()
    addwin.mainloop()


if __name__ == '__main__':
    rand_add(Tk())
