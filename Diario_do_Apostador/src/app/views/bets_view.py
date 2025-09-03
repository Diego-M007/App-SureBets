import flet as ft
from app.services.data_services import *

def bets_view(page: ft.Page):
    
    column_casas = ft.Column(
            controls=[]
        )
    
    def apagar_casa(e):
        try:
            apagar_casa_id(e.control.data)
            atualizar_lista_casas()
        except:
            print("Erro View ao deletar casa")

    def atualizar_lista_casas():
        try:
            column_casas.controls.clear()
            lista_bet = listar_casas_apostas()
            for bet in lista_bet:
                column_casas.controls.append(
                    ft.Card(
                        content=ft.Container(
                            content=ft.Column(
                                [
                                    ft.ListTile(
                                        leading=ft.Icon(ft.Icons.ALBUM),
                                        title=ft.Text(str(bet.nome)),
                                        subtitle=ft.Text(
                                            bet.id
                                        ),
                                    ),
                                    ft.Row(
                                        [ft.TextButton("Apagar",data=bet.id, on_click=apagar_casa), ft.TextButton("Editar")],
                                        alignment=ft.MainAxisAlignment.END,
                                    ),
                                ]
                            ),
                            width=400,
                            padding=10,
                        ),
                        shadow_color=ft.Colors.ON_SURFACE_VARIANT,
                    ))
            print("Casa adicionada com sucesso !")
            page.update()
        except:
            print("Erro ao atualizar casas")
        


    def btn_add(e):
        try:
            adicionar_casa_aposta(input_bets.value)
            input_bets.value = ""
            atualizar_lista_casas()
            page.update()
        except Exception as erro:
            print(f"erro ao adicionar casa de aposta. ERRO: {erro}")
        
            
    


    input_bets = ft.TextField(
        hint_text="Digite o nome da Casa de aposta",
        label="Nome Bet",
    )

    btn_add_bet = ft.ElevatedButton(
        "Add",
        on_click=btn_add
    )

    

    row_add = ft.Row(
        controls=[
            input_bets, btn_add_bet
        ]
    )

    

    column_main = ft.Column(
        controls=[
            row_add, column_casas
        ]
    )


    atualizar_lista_casas()

    return[ 
        column_main
    ]

    


