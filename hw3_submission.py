import flet as ft 

def main(page: ft.Page):
    page.title = "HW 3 Website"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    def validate_age():
        print(text_input.value)
        if not text_input.value.isdigit():
            text_hello.value = "Введите корректный возраст"
            text_hello.color = ft.Colors.YELLOW_900
        else:
            age = int(text_input.value)
            if age>=18:
                text_hello.value = "Доступ разрешен"
                text_hello.color = ft.Colors.GREEN_900
            else:
                text_hello.value = "Доступ запрещен"
                text_hello.color = ft.Colors.RED_900
        text_input.value = ""
    
    text_hello = ft.Text('Hello!', size=25)
    text_input = ft.TextField(label="Введите возраст", on_submit=validate_age)
    btn = ft.ElevatedButton("SEND", on_click=validate_age)
    
    main_object = ft.Row(
        [text_input, btn], 
        alignment=ft.MainAxisAlignment.CENTER
    )
    
    page.add(
        text_hello,
        main_object
    )

ft.app(target=main, view=ft.AppView.WEB_BROWSER)