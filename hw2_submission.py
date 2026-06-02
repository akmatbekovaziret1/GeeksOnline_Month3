import flet as ft 

def main(page: ft.Page):
    count = 0
    
    text_hello = ft.Text("Нажато: 0")
    
    def click_count(e):
        nonlocal count
        count+=1
        text_hello.value = f"Нажато: {count}"
        
    click_btn = ft.ElevatedButton(
        "Press Me",
        on_click = click_count
    )
    
    page.add(
        text_hello,
        click_btn
    )

ft.app(target=main, view=ft.AppView.WEB_BROWSER)