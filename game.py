import pickle
from time import sleep
from tkinter import *
from tkinter import ttk

from PIL import ImageTk, Image


def load_data():
    with open("information.txt", "rb") as f:
        data = pickle.load(f)
        for c in data.keys():
            if len(data[c]) < 10:
                del data[c]
        f.close()
    return data


def dump_data(data):
    with open("information.txt", "wb") as f:
        pickle.dump(data, f)
        f.close()


def dump_used_questions(questions):
    with open("questions.txt", "wb") as f:
        pickle.dump(questions, f)
        f.close()


def load_used_questions():
    with open("questions.txt", "rb") as f:
        questions = pickle.load(f)
        f.close()
    return questions


def add_used_questions(question, val):
    questions = load_used_questions()
    questions[question] = val
    dump_used_questions(questions)


def dump_current_data(data):
    with open("current.txt", "wb") as f:
        pickle.dump(data, f)
        f.close()


def load_current_data():
    with open("current.txt", "rb") as f:
        data = pickle.load(f)
        f.close()
    return data


def separator(data, question):
    s = 0
    y = 0
    n = 0
    for character in data.keys():
        if question in data[character].keys():
            s += 1
            if data[character][question]:
                y += 1
            else:
                n += 1
    add = 0.1 if any(f"האם הדמות שלך היא {name}?" == question for name in data.keys()) else 0
    return abs(y - n) / s + add


def get_question(data):
    if len(data.keys()) == 1:
        return f"האם הדמות שלך היא {list(data.keys())[0]}?"
    questions = set()
    for cha in data.keys():
        for q in data[cha].keys():
            questions.add(q)
    used_questions = load_used_questions()
    questions = questions - set(used_questions)

    best_question = ""
    questions = list(questions)
    best_score = 1.1
    for q in questions:
        sep = separator(data, q)
        if sep < best_score:
            best_question = q
            best_score = sep

    return best_question


def decrease(data, question, answer):
    new = data.copy()
    to_pop = []
    for cha in new.keys():
        if question in new[cha].keys():
            if new[cha][question] != answer:
                to_pop.append(cha)
            # print(cha, new[cha][question] == answer)
        # else:
        #    to_pop.append(cha)

    for c in to_pop:
        new.pop(c)
    print(list(new.keys()))
    return new


def information_update(name, questions):
    data = load_data()
    if name not in list(data.keys()):
        data[name] = dict()
    for q, a in questions.items():
        if a is not None:
            data[name][q] = a

    dump_data(data)


def game(window):
    window.title("Harry Potter Characters Game")
    window.config(background="white")
    window.geometry('500x600')

    lbl = Label(window, text="שלום")
    lbl.config(font=("Courier", 44))
    lbl.config(background="white")
    lbl.pack(anchor='center')

    dump_used_questions(dict())

    with open("information.txt", "rb") as f:
        data = pickle.load(f)
        f.close()

    dump_current_data(data)

    question = get_question(data)
    add_used_questions(question, None)

    que = Message(window, text=question, width=450, justify='center')
    que.config(font=("Courier", 20))
    que.config(background="white")
    que.pack(anchor='center')

    img = ImageTk.PhotoImage(Image.open("hp_image.jpg").resize((500, 300)))
    panel = Label(window, image=img)
    panel.pack(expand="yes")

    add_character = ttk.Combobox(window)
    add_character.config(width=20, values=list(data.keys()), state="disabled")
    add_character.pack()

    def submit():
        name = add_character.get()
        information_update(name, load_used_questions())
        sleep(3)
        window.destroy()

    def no():
        # לשנות את המלאי בהתאם לתשובה, להוסיף את התשובה למאגר התשובות ולעדכן שאלה
        # בנוסף, צריך לבדוק אם נשאר רק מועמד אחד כדי לבדוק אם נמצאה הדמות
        d = load_current_data()
        q = list(load_used_questions().keys())[-1]
        new_data = decrease(d, q, False)
        dump_current_data(new_data)

        add_used_questions(q, False)

        q = get_question(new_data)

        if q:
            add_used_questions(q, None)
            que.config(text=q)
        else:
            add_character.config(state="normal")
            yes_btn.config(text="    הגש   ", command=submit)
            que.config(text=q)

    def yes():
        d = load_current_data()
        q = list(load_used_questions().keys())[-1]

        data = load_data()
        for name in data.keys():
            if f"האם הדמות שלך היא {name}?" == q:
                print(name)
                information_update(name, load_used_questions())
                sleep(5)
                window.destroy()
                return

        new_data = decrease(d, q, True)
        dump_current_data(new_data)

        add_used_questions(q, True)

        q = get_question(new_data)

        if q:
            add_used_questions(q, None)
            que.config(text=q)
        else:
            add_character.config(state="normal")
            yes_btn.config(text="    הגש   ", command=submit)

    def no_idea():
        q = get_question(load_current_data())
        add_used_questions(q, None)
        que.config(text=q)

    yes_btn = Button(window, text="    כן   ", command=yes)
    yes_btn.config(font=("Courier", 20))
    yes_btn.pack(side="left")
    idea_btn = Button(window, text=" לא יודע ", command=no_idea)
    idea_btn.config(font=("Courier", 20))
    idea_btn.pack(side="left")
    no_btn = Button(window, text="   לא    ", command=no)
    no_btn.config(font=("Courier", 20))
    no_btn.pack(side="left")

    window.mainloop()


if __name__ == '__main__':
    game()