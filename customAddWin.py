import pickle
from tkinter import *
from tkinter import ttk
from backhand import add_inf
from game import load_data
from add_win import get_questions

def get_questions():
    with open("information.txt", "rb") as f:
        loaded = pickle.load(f)
        f.close()

    ques = set()
    for name in loaded.keys():
        for d in loaded[name].keys():
            ques.add(d)

    return list(ques)


def adder(addwin):
    data = load_data()
    characters = data.keys()
    questions = get_questions()

    addwin.title("Harry Potter Characters Game")
    addwin.config(background="white")
    addwin.geometry('500x250')

    def known(cha, q):
        if cha in no_ans:
            if q in no_ans[cha]:
                return True
        return False

    def arrange(*args):
        c = choice.get()
        d = load_data()
        qs = list(filter(lambda q: all(f"האם הדמות שלך היא {name}?" not in q for name in characters)  and not known(c, q), questions))
        lbl.config(text= str(len(qs)))
        txt.config(values = qs)
        return qs

    choice = ttk.Combobox(addwin, justify= "center")
    choice.config(values=sorted(characters), font=("Courier", 30))
    choice.bind('<<ComboboxSelected>>', arrange)

    choice.pack()

    lbl = Label(addwin, text="")
    lbl.config(font=("Courier", 30))
    lbl.config(background="white")
    lbl.pack(anchor='center')

    txt = ttk.Combobox(addwin, justify= "center")
    ques = list(filter(lambda q: all(f"האם הדמות שלך היא {name}?" not in q for name in characters), questions))
    txt.config(values=ques, width=80)
    # txt.set("שאלה לדוגמא: האם הדמות שלך נלחמה בקרב שבעת הפוטרים? (נסחו בלשון נקבה)")
    txt.set(ques[0])
    txt.bind('<<ComboboxSelected>>', txt.config(font=("Ariel", int(700/len(txt.get()))), width=80))  # בלי למדא כדי שיבצע גם בפעם הראשונה
    txt.pack()

    que = Label(addwin, text="בחר תשובה")
    que.config(font=("Courier", 30))
    que.config(background="white")
    # que.pack(anchor='center')

    no_ans = {}

    def dont_know():
        cha = choice.get()
        que = txt.get()
        if no_ans.get(cha):
            no_ans[cha].append(que)
        else:
            no_ans[cha] = [que]
        next_question()

    def next_question():
        qs = arrange()
        if len(qs) > 0:
            txt.set(qs[0])
        txt.config(font=("Ariel", int(700 / len(txt.get()))), width=80)

    def ans_yes():
        cha = choice.get()
        que = txt.get()
        add_inf(cha, que, True)
        qs = arrange()
        txt.config(values=qs)
        choice.config(values=sorted(characters))
        next_question()

    def ans_no():
        cha = choice.get()
        que = txt.get()
        add_inf(cha, que, False)
        qs = arrange()
        txt.config(values=qs)
        choice.config(values=sorted(characters))
        next_question()

    yes_btn = Button(addwin, text="   כן   ", command=ans_yes)
    yes_btn.config(font=("Courier", 30))
    yes_btn.pack(side="right")
    no_btn = Button(addwin, text="   לא   ", command=ans_no)
    no_btn.config(font=("Courier", 30))
    no_btn.pack(side="left")
    pass_btn = Button(addwin, text="-", command=dont_know)
    pass_btn.config(font=("Courier", 30))
    pass_btn.pack(side="left")

    addwin.mainloop()


if __name__ == '__main__':
    adder(Tk())