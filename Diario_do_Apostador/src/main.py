import flet as ft
from app.views.bets_view import bets_view
from app.models.models import Criar_tabelas

def main(page: ft.Page):
    page.title = "Diário do Apostador"

    Criar_tabelas()


    def route_change(e: ft.RouteChangeEvent):
        page.views.clear()
        page.views.append(
            ft.View(
                route="/",
                controls=bets_view(page)
            ),

        )

        page.update()

    def view_pop(view: ft.View):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go(page.route)
   


ft.app(main)

