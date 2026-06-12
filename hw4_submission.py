import flet as ft



def main(page: ft.Page):
    page.title = "Best Website"
    page.theme_mode = ft.ThemeMode.LIGHT
    #page.vertical_alignment = ft.MainAxisAlignment.CENTER
    #page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    
    greeting_history = []
    
    greeting_text = ft.Text("История приветствий: ")
    
    def text_name(e):
        '''
        Замечание
        Метод strip() убирает только пробелы которые стоят в начале и в конце от других знаков.
        Например, {"  1", " 1 1 ", "1 a  "} преобразуются в {"1", "1 1", "1 a"}
        Мы использовали это метод для простой проверки что имя существует.
        
        Одно из требований дз следующее:
        >Запретить добавлять имена, состоящие только из цифр (метод .isdigit()). Если ввели только цифры — писать: "Имя не может состоять из цифр!".
        Если использовать strip() для name, то " 1 1" будет считаться как валидное значение, так как, технически, не будет состоять только из цифр.
        Собственно, встает вопрос что с этим делать. Можно использовать replace() чтобы убрать все пробелы.
        Но я в своем решении решил принимать пробелы. Оставил эту заметку чтобы дать знать об осведомленности
        ''' 
        name = text_input.value.strip()
        text_input.value = ""
        # Проверка существования имени
        if not name:
            text_hello.color = ft.Colors.RED_900
            text_hello.value="Пожалуйста, укажите ваше имя!"
            return
        
        # Имя не должно состоять лишь из цифр
        if name.isdigit():
            text_hello.color = ft.Colors.RED_900
            text_hello.value = "Имя не может состоять из цифр!"
            return
        
        if name in greeting_history:
            text_hello.color = ft.Colors.RED_900
            text_hello.value = "Это имя уже в истории!"
            return
        
        
        else:
            print(text_input.value)
            text_hello.value = f"Привет {text_input.value}"
            
            # Валидация
            if len(name)<2:
                return
            
            if len(greeting_history)<5:
                greeting_history.insert(0, name)
                print(greeting_history)
                greeting_text.value = f"История приветствий: \n" + "\n".join(greeting_history)
            else:
                # Удаляю последний элемент, так как новые имена добавляются в начале списка
                greeting_history.pop()
                greeting_history.insert(0, name)
                print(greeting_history)
                greeting_text.value = f"История приветствий: \n" + "\n".join(greeting_history)
            
    def thememode():
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT

    def clear_history():
        print(greeting_history)
        greeting_history.clear()
        greeting_text.value = "История приветствий: \n"
    
    
    text_hello = ft.Text('Привет', color=ft.Colors.GREEN_900, size=25)
    text_input = ft.TextField(label="Пожалуйста, введите имя", on_submit=text_name, expand=False)
    btn = ft.ElevatedButton("SEND", on_click=text_name)
    
    theme_btn = ft.IconButton(icon = ft.Icons.BRIGHTNESS_7, on_click = thememode)
    
    clear_btn = ft.IconButton(icon = ft.Icons.DELETE, on_click = clear_history)
    
    main_object = ft.Row(
        [text_input, btn], 
        alignment=ft.MainAxisAlignment.CENTER
    )
    
    text_row = ft.Row(
        controls = [text_hello],
        alignment = ft.MainAxisAlignment.CENTER
    )
    
    control_row = ft.Row(
        controls = [theme_btn, clear_btn],
        alignment = ft.MainAxisAlignment.CENTER
    )
    
    page_layout = ft.Column(
        controls = [control_row, text_row, main_object, greeting_text],
        horizontal_alignment = ft.CrossAxisAlignment.CENTER,
        alignment= ft.MainAxisAlignment.CENTER
    )
    page.add(
        page_layout
    )
    
ft.app(target=main, view=ft.AppView.WEB_BROWSER)
