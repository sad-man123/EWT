import os, py7zr, random, art, json, func
from array import array
from simple_term_menu import TerminalMenu


class Main:
    def __init__(self, data=None, debug=None):
        self.debug = debug
        self.bool_text = False
        if not data:
            self.data = json.loads(open("settings.json", "r").read())
        else:
            self.data = data

        self.inside_menu_bool = False
        self.local_data = json.loads(open("settings_local.json", "r").read())
        self.answer_array = []
        self.init_kwagrs()

    def conver_ewt_to_zewt(self, file=None):
        if not file:
            file = self.data["file"]
        print(file)
        with py7zr.SevenZipFile(file.replace(".ewtf", ".zewtf"), "w", password=self.local_data["password"]) as f:
            f.write(file)
        os.remove(file)

    def set_text(self, text):
        self.inp_text = text

    def set_math(self, math):
        self.data["math"] = math

    def inside_menu(self):
        self.inside_menu_bool = True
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
        self.inp_text = open(self.local_data["input_file"], "r").read()
        self.out_file = open(self.local_data["out_file"], "wb")

        self.terminal_start_menu = TerminalMenu(self.start_menu)
        self.terminal_global_settings = TerminalMenu(self.global_settings_menu)
        self.terminal_read = TerminalMenu(self.read_menu)
        self.terminal_write = TerminalMenu(self.write_menu)
        self.answer_array = self.solve_math(self.equation, range(1, len(self.inp_text) + 1), self.inp_text)

        while self.menu_bool:
            art.tprint("ewt")
            self.menu_entry_index = self.terminal_start_menu.show()
            self.menu_entry = self.start_menu.index(self.terminal_start_menu.chosen_menu_entry) + 1
            os.system("clear")
            if self.menu_entry == 1:
                write_now = self.terminal_write.show()
                if write_now == 0:
                    sus = self.write(self.answer_array)
                    if sus:
                        print("successfully")
                    else:
                        print("Not successfully")
                elif write_now == 1:
                    self.write(self.answer_array)
                    self.conver_ewt_to_zewt()

            elif self.menu_entry == 2:
                self.read_menu_index = self.terminal_read.show()
                if ".zewtf" in self.path_and_file:
                    self.convert_zewt_to_ewt(self.path_and_file)
                    self.path_and_file = self.path_and_file.replace(".zewtf", ".ewtf")
                out_text = self.read(self.path_and_file)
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

    def convert_zewt_to_ewt(self, file=None):
        if not file:
            file = self.data["file"]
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

    def read(self, file=None) -> str:
        if not file:
            file = self.data["file"]
        if self.debug or self.inside_menu_bool:
            print("read")
        t = ""
        end = ""

        # Проачтение и декодирование теста с файла
        ewt_file = open(file, "rb")
        text = ewt_file.read().decode()

        # Одекватный перевод из букв в биты, да ты додумался
        for i in text:
            r = bin(ord(i))[2:]
            t += "0"*(8-len(r))+r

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


    def init_kwagrs(self):
        self.equation = self.data["math"]
        self.path_and_file = self.data["file"]
        if self.inside_menu_bool:
            self.inp_text = open(self.local_data["input_file"], "r").read()


    def write(self, answers=None) -> bool:
        if not answers:
            answers = self.solve_math(self.equation, range(0, len(self.inp_text)), self.inp_text)
        file = self.data["file"]
        text = self.inp_text
        if self.debug or self.inside_menu_bool:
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
        if self.debug or self.inside_menu_bool:
            print(len(end_line), "len end line")
        remainder = 8 - len(end_line) % 8
        if self.debug or self.inside_menu_bool:
            print(remainder, "remaider")

        # Добавление остатка в начало конечной строки
        for i in range(0, remainder):
            t += random.choice(["0", "1"])

        #Завершение и запись с выводом конечной строки
        end_line = end_line + t
        ewt_file.write(self.binary_to_text(end_line).encode())
        ewt_file.close()

        if self.read(file) == text:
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
