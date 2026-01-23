import main

encript = main.Main(data={"math": "3", "factor_x": 1, "factor_y": 1, "file": "test.ewtf"})
encript.set_text("How are you?")
encript.write()
encript.read()
encript.inside_menu()