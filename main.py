import os, py7zr, random, art, json, func
from array import array
from simple_term_menu import TerminalMenu


class Main:
    def __init__(self):
        self.start_menu = ["  write",
                           "  read",
                           "  settings",
                           "  exit"]
        self.read_menu = ["  1-file",
                          "  2-console"]
        self.global_settings_menu = ["  main",
                                     "  local",
                                     "  exit"]
        self.write_menu = ["  ewt",
                           "  zewt"]
        self.menu_bool = True
        self.data = json.loads(open("settings.json", "r").read())
        self.local_data = json.loads(open("settings_local.json", "r").read())
        self.answer_array = []
        self.out_file = open(self.local_data["out_file"], "wb")
        self.init_kwagrs()
        self.terminal_start_menu = TerminalMenu(self.start_menu)
        self.terminal_global_settings = TerminalMenu(self.global_settings_menu)
        self.terminal_read = TerminalMenu(self.read_menu)
        self.terminal_write = TerminalMenu(self.write_menu)
        self.answer_array = self.solve_math(self.equation, range(1, len(self.inp_text)+1), self.inp_text)

        while self.menu_bool:
            art.tprint("ewt")
            self.menu_entry_index = self.terminal_start_menu.show()
            self.menu_entry = self.start_menu.index(self.terminal_start_menu.chosen_menu_entry)+1
            os.system("clear")
            if self.menu_entry == 1:
                write_now = self.terminal_write.show()
                if write_now == 0:
                    sus = self.write_file_ewt_1(self.answer_array, self.inp_text, self.path_and_file)
                    if sus:
                        print("successfully")
                    else:
                        print("Not successfully")
                elif write_now == 1:
                    self.conver_ewt_to_zewt(self.answer_array, self.inp_text, self.path_and_file.replace(".ewtf", ".zewtff"))

            elif self.menu_entry == 2:
                self.read_menu_index = self.terminal_read.show()
                if ".zewtf" in self.path_and_file:
                    self.convert_zewt_to_ewt(self.path_and_file)
                    self.path_and_file = self.path_and_file.replace(".zewtf", ".ewtf")
                out_text = self.read_ewt_file(self.answer_array, self.path_and_file)
                if self.read_menu_index == 0:
                    self.out_file = open(self.local_data["out_file"], "w")
                    self.out_file.write(out_text)
                    self.out_file.close()
                else:
                    print(out_text)

            elif self.menu_entry == 3:
                settings_menu_now = self.terminal_global_settings.show()
                if settings_menu_now == 0:
                    self.data_array = []
                    for i in self.data:
                        self.data_array.append(f"  {i}: {self.data[i]}")
                    self.data_array.append("  exit")
                    self.terminal_settings = TerminalMenu(self.data_array)
                    self.setting_now = self.terminal_settings.show()
                    if len(self.data_array) - self.setting_now == 1:
                        continue
                    setting_now = self.data_array[self.setting_now].replace("  ", "")
                    setting_now = setting_now[:setting_now.index(":")]
                    setting_out = input(":")
                    self.data[setting_now] = setting_out
                    self.init_kwagrs()
                elif settings_menu_now == 1:
                    self.data_array = []
                    for i in self.local_data:
                        self.data_array.append(f"  {i}: {self.local_data[i]}")
                    self.data_array.append("  exit")
                    self.terminal_settings = TerminalMenu(self.data_array)
                    self.setting_now = self.terminal_settings.show()
                    if len(self.data_array) - self.setting_now == 1:
                        continue
                    setting_now = self.data_array[self.setting_now].replace("  ", "")
                    setting_now = setting_now[:setting_now.index(":")]
                    setting_out = input(":")
                    self.local_data[setting_now] = setting_out
                    self.init_kwagrs()
            else:
                self.menu_bool = False

        open("settings.json", "w").write(json.dumps(self.data))
        open("settings_local.json", "w").write(json.dumps(self.local_data))
        # self.write_file_ewt(self.answer_array, self.inp_text, self.path_and_file)
        # self.read_ewt_file(self.answer_array, self.path_and_file)

    def conver_ewt_to_zewt(self, answers: array, text: str, file: str):
        local_ewt = file.replace(".zewtf", ".ewtf")
        self.write_file_ewt_1(answers, text, local_ewt)
        with py7zr.SevenZipFile(file, "w", password=self.local_data["password"]) as f:
            f.write(local_ewt)
            print(1)
        os.remove(local_ewt)

    def convert_zewt_to_ewt(self, file):
        with open(file, "rb") as f1:
            with open(file.replace(".zewtf", ".7z"), "wb") as f2:
                f2.write(f1.read())

        with py7zr.SevenZipFile(file.replace(".zewtf", ".7z"), "r", password=self.local_data["password"]) as f:
            f.extractall()
        os.remove(file.replace(".zewtf", ".7z"))

    def binary_to_text(self, binary_string) -> str:
        # Разбить двоичную строку на байты по 8 символов
        bytes_list = [binary_string[i:i + 8] for i in range(0, len(binary_string), 8)]
        # Преобразовать каждый байт в символ
        text_chars = [chr(int(byte, 2)) for byte in bytes_list]
        # Объединить символы в одну строку
        return "".join(text_chars)

    def read_ewt_file(self, answer: array, file: str) -> str:
        print("read")

        t = ""
        te = ""
        end = ""
        remainder = 7

        # Проачтение и декодирование теста с файла
        ewt_file = open(file, "rb")
        text = ewt_file.read().decode()

        # Одекватный перевод из букв в биты, да ты додумался
        for i in text:
            r = bin(ord(i))[2:]
            t += "0"*(8-len(r))+r

        # Получение остатки из готовой функции
        # remainder = (len(t) - sum(answer)) % 8 -1 +1
        # print(remainder)
        # if remainder < 0:
        #     remainder += 8
        #
        # # Снос остатка из начала начальной строки
        # remainder = 0
        # t = t[remainder+1:]
        index_now = 0

        # Разделение по битам
        while True:
            i = self.solve_math(self.equation, [index_now+1], "")
            # Уборка мусора, видишь, даже функции умеют убираться, а ты нет
            for ii in range(0, i[0]):
                t = t[1:]
            end += t[0:8]# + " " # для Дебага
            t = t[8:]
            index_now += 1
            if len(t) < 8:
                break

        # Вывод конечных данных и тестовый Hello World

        return self.binary_to_text(end)
        # print("Hello World")

        # Тоже самое, только побитовая запись Hello World
        # for i in "Hello World":
        #     te += format(i.encode()[0], "08b") + " "
        # print(te)
        # print(end, 2)

    def init_kwagrs(self):
        self.equation = self.data["math"]
        self.path_and_file = self.data["file"]
        self.inp_text = open(self.local_data["input_file"], "r").read()
        # with open(self.local_data["input_file"], "rb") as f:
        #     with open("bridge.txt", "wb") as f2:
        #         f2.write(f.read())
        #     with open("bridge.txt", "rb") as f2:
        #         self.inp_text = f2.read()[5:].decode()
        self.bite_inp_text = ""

    def write(self, answers: array, byte: str, file):
        print("write")
        end_line = ""
        t = ""
        index_now = 0

        bytes_list = [byte[i:i + 8] for i in range(0, len(byte), 8)]
        answers = self.solve_math("x", range(0, len(bytes_list)))
        self.answer_array = answers

        for i in bytes_list:
            for ii in range(0, answers[index_now]):
                end_line += random.choice(["0", "1"])

            end_line += i
            index_now += 1

            # Вывод размера в символах по байту и так же остатка
        print(len(end_line), "len end line")
        remainder = 8 - len(end_line) % 8
        print(remainder, "remaider")

        # Добавление остатка в начало конечной строки
        for i in range(0, remainder):
            t += random.choice(["0", "1"])

        # Завершение и запись с выводом конечной строки
        end_line = t + end_line
        ewt_file = open(file, "wb")
        ewt_file.write(self.binary_to_text(end_line).encode())
        ewt_file.close()


    def write_file_ewt_1(self, answers: array, text: str, file: str) -> bool:
        # end_line = format(text.encode("utf-8")[0], "08b")
        print("write")
        end_line = ""
        t = ""
        index_now = 0

        ewt_file = open(file, "wb")

        #Проходимся по первичному тексту
        for i in text:
            # расставляем случайные биты
            for ii in range(0, answers[index_now]):
                end_line += random.choice(["0", "1"])

            end_line += format(text.encode("utf-8")[index_now], "08b")
            index_now += 1
        #Вывод размера в символах по байту и так же остатка
        print(len(end_line), "len end line")
        remainder = 8 - len(end_line) % 8
        print(remainder, "remaider")

        # Добавление остатка в начало конечной строки
        for i in range(0, remainder):
            t += random.choice(["0", "1"])

        #Завершение и запись с выводом конечной строки
        end_line = end_line + t
        ewt_file.write(self.binary_to_text(end_line).encode())
        ewt_file.close()

        if self.read_ewt_file(answers, file) == text:
            return True
        return False
    def solve_math(self, equation: str, rg, text: str) -> array:
        if equation == "L":
            ends_array = func.Main.main(self, text)
        else:
            equation = equation.replace("^", "**")
            ends_array = []
            for i in rg:
                end_equation = equation.replace("x", str(i * int(self.data["factor_x"])))
                answer = eval(end_equation) * int(self.data["factor_y"])
                ends_array.append(answer)
        return ends_array

Main()
