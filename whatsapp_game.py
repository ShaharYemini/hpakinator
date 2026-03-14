from time import sleep

from selenium import webdriver

from classes import classes
from game import load_data, dump_current_data, decrease, get_question, add_used_questions, dump_used_questions, \
    load_current_data, load_used_questions, information_update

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
chat_name = "ינון ימיני"
# chat_name = "אקינטור הארי פוטר - אימון"
# chat_name = "דוד אלנתן"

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
msg = "יש לענות לשאלות הבוט במילים '#כן','#לא','#לא יודע/ת'"
message_box.send_keys(msg)
message_box.send_keys("\n")

current_data = load_data()
dump_current_data(current_data)
dump_used_questions(dict())

q = get_question(current_data)
add_used_questions(q, None)
message_box.send_keys(q)
message_box.send_keys("\n")

while True:

        last = chrome_browser.find_elements_by_xpath('//div[@class="{}"]'.format(classes["other_message1"]))[-1]
        txt = last.find_element_by_class_name(classes["text1"]).text
        txt2 = past.find_element_by_class_name(classes["text1"]).text
        id1 = last.id
        id2 = past.id

        my_last = chrome_browser.find_elements_by_xpath('//div[@class="{}"]'.format(classes["my_message"]))[-1]
        my_msg = my_last.find_element_by_class_name(classes["text1"]).text
        if my_msg.startswith("#"):
            txt = my_msg
        if (id1 != id2 or txt != txt2) and txt.startswith("#"):
            txt = txt[1:]

            if txt == "כן":
                sleep(1)
                d = load_current_data()
                q = list(load_used_questions().keys())[-1]

                data = load_data()
                for name in data.keys():
                    if f"האם הדמות שלך היא {name}?" == q:
                        print(name)
                        information_update(name, load_used_questions())

                        msg = "הדמות נוחשה בהצלחה! דמות חדשה;"
                        message_box.send_keys(msg)
                        message_box.send_keys("\n")

                        current_data = load_data()
                        dump_current_data(current_data)
                        dump_used_questions(dict())

                        """
                        current_data = load_data()
                        dump_current_data(current_data)
                        dump_used_questions(dict())

                        q = get_question(current_data)
                        add_used_questions(q, None)
                        message_box.send_keys(q)
                        message_box.send_keys("\n")
                        """
                        break

                new_data = decrease(d, q, True)
                dump_current_data(new_data)

                add_used_questions(q, True)

                q = get_question(new_data)

                if q:
                    add_used_questions(q, None)
                    message_box.send_keys(q)
                    message_box.send_keys("\n")
                else:
                    pass

            elif txt == "לא":
                d = load_current_data()

                q = list(load_used_questions().keys())[-1]
                new_data = decrease(d, q, False)
                dump_current_data(new_data)

                add_used_questions(q, False)

                q = get_question(new_data)

                if q:
                    add_used_questions(q, None)
                    message_box.send_keys(q)
                    message_box.send_keys("\n")
                else:
                    message_box.send_keys("כנראה שהדמות לא במאגר או שהוזן מידע שגוי\n מי היא הדמות שלך?")
                    message_box.send_keys("\n")
                    """
                    current_data = load_data()
                    dump_current_data(current_data)
                    dump_used_questions(dict())

                    q = get_question(current_data)
                    add_used_questions(q, None)
                    message_box.send_keys(q)
                    message_box.send_keys("\n")
                    """
            elif txt == "לא יודע" or txt == "לא יודעת":
                q = get_question(load_current_data())
                add_used_questions(q, None)
                message_box.send_keys(q)
                message_box.send_keys("\n")

            past = last

