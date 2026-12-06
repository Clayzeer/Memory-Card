

#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QRadioButton, QGroupBox, QButtonGroup
from random import shuffle, randint
from time import time

#создание приложения и главного окна
class Question():
    def __init__(self, question_1, right_answer, wrong_1, wrong_2, wrong_3):
        self.question_1 = question_1
        self.right_answer = right_answer
        self.wrong_1 = wrong_1
        self.wrong_2 = wrong_2
        self.wrong_3 = wrong_3

app = QApplication([])
main_win = QWidget()
main_win.resize(400, 200)
main_win.setWindowTitle('Memory Card')
question_list = list()
question_list.append(Question('Государственный язык Бразилии?', 'Бразильский', 'Итальянский', 'Испанский', 'Португальский'))
question_list.append(Question('Какой национальности не существует?', 'Энцы', 'Смурфы', 'Чулымцы', 'Алеуты'))
question_list.append(Question('Сталица Эстонии?', 'Таллин', 'Москва', 'Хельсинки', 'Пхеньян'))
question_list.append(Question('С какой страной у России самая протяжённая граница?', 'Казахстан', 'Китай', 'Украина', 'КНДР'))
question_list.append(Question('Самое солёное море в мире?', 'Мёртвое', 'Красное', 'Чёрное', 'Белое'))

start = time()
finish = 0

#создание виджетов главного окна
text_big = QLabel('Какой национальности не существует?')
RadioGroupBox = QGroupBox('Варианты ответов')
RadioGroup = QButtonGroup()

num_1 = QRadioButton('Энцы')
num_2 = QRadioButton('Смурфы')
num_3 = QRadioButton('Чулымцы')
num_4 = QRadioButton('Алеуты')

RadioGroup.addButton(num_1)
RadioGroup.addButton(num_2)
RadioGroup.addButton(num_3)
RadioGroup.addButton(num_4)

v_line = QVBoxLayout()
g_line1 = QHBoxLayout()
g_line2 = QHBoxLayout()

g_line1.addWidget(num_1)
g_line1.addWidget(num_2)
g_line2.addWidget(num_3)
g_line2.addWidget(num_4)

v_line.addLayout(g_line1)
v_line.addLayout(g_line2)
RadioGroupBox.setLayout(v_line)

AnsGroupBox = QGroupBox('Результат теста')
text_result = QLabel('Правильно / Неправильно')
text_correct = QLabel('')

v_line_2 = QVBoxLayout()
v_line_2.addWidget(text_result)
v_line_2.addWidget(text_correct, alignment=Qt.AlignCenter)
AnsGroupBox.setLayout(v_line_2)

btn_OK = QPushButton('Ответить')

mainLayout = QVBoxLayout()
mainLayout.addWidget(text_big, alignment=Qt.AlignCenter)
mainLayout.addWidget(RadioGroupBox)
mainLayout.addWidget(AnsGroupBox)
mainLayout.addWidget(btn_OK)
AnsGroupBox.hide()

main_win.setLayout(mainLayout)

#обработка нажатий на переключатели
answers = [num_1, num_2, num_3, num_4]
right_answer = ''
score = 0

def next():
    if btn_OK.text() == 'Ответить':
        check_answer()
    else:
        next_quastion()

def show_queshion():
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText('Ответить')
    RadioGroup.setExclusive(False)
    num_1.setChecked(False)
    num_2.setChecked(False)
    num_3.setChecked(False)
    num_4.setChecked(False)
    RadioGroup.setExclusive(True)

def show_correct(res):
    text_result.setText(res)
    text_correct.setText('Правильный ответ: ' + right_answer)
    show_result()

def check_answer():
    global score

    if RadioGroup.checkedButton() is None:
        return

    if RadioGroup.checkedButton().text() == right_answer:
        score += 1
        show_correct('Правильно')
    else:
        show_correct('Неправильно')

def next_quastion():
    cur_question = randint(0, len(question_list) - 1)
    main_win.curQuastion += 1

    if main_win.curQuastion >= len(question_list):
        show_final_result()
        return

    q = question_list[cur_question]
    ask(q)

def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText('Следующий вопрос')

def show_final_result():
    global start
    finish = time()
    RadioGroupBox.hide()
    AnsGroupBox.hide()
    text_big.setText(
        'Тест завершён!\n'
        f'Твой результат: {score} из {len(question_list)} баллов\n'
        f'Время выполнения: {int(finish - start)}')
    btn_OK.hide()

def ask(q: Question):
    global right_answer
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong_1)
    answers[2].setText(q.wrong_2)
    answers[3].setText(q.wrong_3)
    right_answer = q.right_answer
    text_big.setText(q.question_1)
    show_queshion()

main_win.curQuastion = -1
next_quastion()

btn_OK.clicked.connect(next)

#отображение окна приложения
main_win.show()
app.exec_()
