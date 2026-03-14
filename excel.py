from openpyxl import Workbook, load_workbook
import pickle

from add_win import get_questions
from game import load_data

class Database:
    def __init__(self, title="DEFAULT", rows=None, columns=None, save=True):
        if columns is None:
            columns = []
        if rows is None:
            rows = []
        self.workbook = Workbook()
        self.sheet = self.workbook.active
        self.sheet.title = title
        self.rows = rows
        self.columns = columns
        for i, r in enumerate(rows):
            self.__set(column=1, row=i + 2, value=r)
        for j, c in enumerate(columns):
            self.__set(row=1, column=j + 2, value=c)
        with open(title + ".txt", "wb") as f:
            data = {"rows": self.rows, "columns": self.columns}
            pickle.dump(data, f)
            f.close()
        if save:
            self.save()

    def save(self, path=None):
        if path is None:
            path = self.sheet.title

        self.workbook.save(path + ".xlsx")
        with open(path + ".txt", "wb") as f:
            data = {"rows": self.rows, "columns": self.columns}
            pickle.dump(data, f)
            f.close()

    def load(self, path=None):
        if path is None:
            path = self.sheet.title

        self.workbook = load_workbook(path + ".xlsx")
        self.sheet = self.workbook.active
        with open(path + ".txt", "rb") as f:
            data = pickle.load(f)
            self.rows = data["rows"]
            self.columns = data["columns"]
            f.close()

    def __get(self, row, column):
        cell = self.sheet.cell(row, column)
        return cell.value

    def __set(self, row, column, value):
        cell = self.sheet.cell(row, column)
        cell.value = value

    def get(self, row, column):
        r = self.rows.index(row) +2
        c = self.columns.index(column) +2
        return self.__get(r, c)

    def set(self, row, column, value):
        r = self.rows.index(row) +2
        c = self.columns.index(column) +2
        self.__set(r, c, value)


if __name__ == '__main__':
    data = load_data()

    ques = get_questions()
    chars = data.keys()

    print(ques)
    print(chars)

    db = Database(title="database", rows=ques, columns=list(chars))
    for character in data:
        for q, a in data[character].items():
            db.set(row=q, column=character, value=a)
    db.save()


