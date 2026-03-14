from time import sleep

from selenium import webdriver
from classes import classes
from add_win import get_questions
from backhand import add_inf
from data import questions_num
from game import load_data
from random_add import question_with_no_ans, get_character, load_no_ans, dump_no_ans

options = webdriver.ChromeOptions()
options.add_argument('--user-data-dir=C:/Users/USER/Desktop/new folder/driver/User Data')
options.add_argument('--profile-directory=Default')

chrome_browser = webdriver.Chrome(executable_path='C:/Users/USER/PycharmProjects/Selenium/chromedriver.exe',
                                  options=options)
chrome_browser.get('https://web.whatsapp.com/')


# chat_name = "בוחנים את מי שרוצה להיבחן"
# chat_name = "אודיסיאה מחזור בר ו ז🦆"
# chat_name = "ינון ימיני"
# chat_name = "🦅רייבנקלו🦅"
# chat_name = "ניתאי זוננפלד"
# chat_name = "זום חידון התנך חומר"
# chat_name = "דוד אהרן"
# chat_name = "אורי חג'ג'"
# chat_name = "ינון ימיני"
# chat_name = "ידידיה"
# chat_name = "מתן טרטנר"
chat_name = "אקינטור הארי פוטר - אימון"

while True:
    try:
        group = chrome_browser.find_element_by_xpath('//span[@title="{}"]'.format(chat_name))
        break
    except:
        chrome_browser.implicitly_wait(1)

group.click()

while True:
    try:
        past = \
        chrome_browser.find_elements_by_xpath('//div[@class="{}"]'.format(classes["other_message1"]))[-2]
        break
    except:
        chrome_browser.implicitly_wait(1)

print("working!")
# הודעות כניסה

message_box = chrome_browser.find_elements_by_xpath('//div[@class="{}"]'.format(classes["message_box"]))[-1]
message_box.send_keys("*אקינטור הצטרף לצ'אט*\n")
msg = "יש לענות לשאלות הבוט בתשובות כ (כן), ל (לא), ו ע (עבור)"
message_box.send_keys(msg)

message_box.send_keys("\n")


no_ans = load_no_ans()
answers = []
Q = True


cha = get_character(no_ans)
question = question_with_no_ans(cha, no_ans)
if question:
    message_box.send_keys(f"*{cha}:* {question}")
    message_box.send_keys("\n")

else:
    raise Exception("NO ANSWER!")

QS = 0
while True:

        NQS = questions_num()
        if NQS % 30 == 0 and NQS != QS:
            message_box.send_keys(f"רק עוד {NQS} שאלות!")
            message_box.send_keys("\n")
            QS = NQS

        last = chrome_browser.find_elements_by_xpath('//div[@class="{}"]'.format(classes["other_message1"]))[-1]
        txt = last.find_element_by_class_name(classes["text1"]).text
        txt2 = past.find_element_by_class_name(classes["text1"]).text

        id1 = last.id
        id2 = past.id

        my_last = chrome_browser.find_elements_by_xpath('//div[@class="{}"]'.format(classes["my_message"]))[-1]
        my_msg = my_last.find_element_by_class_name(classes["text1"]).text
        if len(my_msg) == 1:  # my_msg.startswith("#"):
            txt = my_msg
            id1 = my_last.id
        if (id1 != id2 or txt != txt2) and len(txt) == 1: # txt.startswith("#"):
            # txt = txt[1:]

            if txt == "כ":
                add_inf(cha, question, True)

                cha = get_character(no_ans)
                question = question_with_no_ans(cha, no_ans)
                if question:
                    message_box.send_keys(f"*{cha}:* {question}")
                    message_box.send_keys("\n")

                else:
                    raise Exception("NO ANSWER!")

            elif txt == "ל":
                add_inf(cha, question, False)

                cha = get_character(no_ans)
                question = question_with_no_ans(cha, no_ans)
                if question:
                    message_box.send_keys(f"*{cha}:* {question}")
                    message_box.send_keys("\n")

                else:
                    raise Exception("NO ANSWER!")

            elif txt == "ע":
                if cha in no_ans.keys():
                    no_ans[cha].append(question)
                else:
                    no_ans[cha] = [question]
                dump_no_ans(no_ans)

                cha = get_character(no_ans)
                question = question_with_no_ans(cha, no_ans)
                if question:
                    message_box.send_keys(f"*{cha}:* {question}")
                    message_box.send_keys("\n")

                else:
                    raise Exception("NO ANSWER!")

            past = last
            continue




