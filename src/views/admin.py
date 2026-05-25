import flet as ft
from flet import Colors

from src.models.product_store import (
    load_products,
    add_product,
    delete_product,
    update_product
)


def admin_view(page: ft.Page):

    page.bgcolor = "#f4f6f9"

    edit_id = None

    name_field = ft.TextField(
        label="Назва",
        width=200,
        border_radius=12,
        filled=True,
        bgcolor="white"
    )

    price_field = ft.TextField(
        label="Ціна",
        width=120,
        border_radius=12,
        filled=True,
        bgcolor="white"
    )

    count_field = ft.TextField(
        label="Кількість",
        width=120,
        border_radius=12,
        filled=True,
        bgcolor="white"
    )

    rows = ft.Column(spacing=10)


    def on_delete(product_id):
        delete_product(product_id)
        update_products()
        page.update()


    def on_edit(item):
        nonlocal edit_id

        edit_id = item["id"]

        name_field.value = item["name"]
        price_field.value = str(item["price"])
        count_field.value = str(item["count"])

        page.update()


    def on_save(e):
        nonlocal edit_id

        if not name_field.value:
            return

        if edit_id is None:
            add_product(
                name_field.value,
                float(price_field.value),
                int(count_field.value)
            )
        else:
            update_product(
                edit_id,
                name_field.value,
                price_field.value,
                count_field.value
            )
            edit_id = None

        name_field.value = ""
        price_field.value = ""
        count_field.value = ""

        update_products()
        page.update()


    def update_products():
        rows.controls.clear()

        products = load_products()

        for item in products:
            rows.controls.append(
                ft.Container(
                    padding=15,
                    border_radius=16,
                    bgcolor="white",
                    border=ft.border.all(1, "#e5e7eb"),
                    shadow=ft.BoxShadow(
                        blur_radius=8,
                        color="#dcdcdc",
                        offset=ft.Offset(0, 2)
                    ),

                    content=ft.Row(
                        [
                            ft.Text(
                                str(item["id"]),
                                width=40,
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(
                                item["name"],
                                expand=2,
                                weight=ft.FontWeight.W_600
                            ),

                            ft.Text(
                                str(item["price"]),
                                width=80,
                                color="#374151"
                            ),

                            ft.Container(
                                width=80,
                                padding=8,
                                border_radius=10,
                                bgcolor="#e8f5e9",
                                content=ft.Text(
                                    str(item["count"]),
                                    text_align=ft.TextAlign.CENTER,
                                    color="#2e7d32",
                                    weight=ft.FontWeight.BOLD
                                )
                            ),

                            ft.Row(
                                [
                                    ft.IconButton(
                                        icon=ft.Icons.EDIT_OUTLINED,
                                        icon_color="#2563eb",
                                        tooltip="Редагувати",
                                        on_click=lambda e, i=item: on_edit(i)
                                    ),

                                    ft.IconButton(
                                        icon=ft.Icons.DELETE_OUTLINE,
                                        icon_color="#ef4444",
                                        tooltip="Видалити",
                                        on_click=lambda e, pid=item["id"]: on_delete(pid)
                                    ),
                                ],
                                width=100,
                            )
                        ]
                    )
                )
            )

        page.update()


    update_products()

    return ft.View(
        route="/admin",
        controls=[

            ft.AppBar(
                title=ft.Text(
                    "Адмін панель",
                    weight=ft.FontWeight.BOLD,
                    color=Colors.BLACK
                ),
                bgcolor=Colors.GREY_300,
                center_title=True,
            ),

            ft.Container(
                padding=30,
                expand=True,
                bgcolor="#f5f6fa",

                content=ft.Column(
                    [

                        ft.Text(
                            "📦 Склад товарів",
                            size=30,
                            weight=ft.FontWeight.BOLD,
                            color="#111827"
                        ),

                        ft.Container(
                            padding=20,
                            border_radius=20,
                            bgcolor="white",
                            shadow=ft.BoxShadow(
                                blur_radius=10,
                                color="#d9d9d9",
                                offset=ft.Offset(0, 3)
                            ),

                            content=ft.Row(
                                [
                                    name_field,
                                    price_field,
                                    count_field,

                                    ft.Button(
                                        "Зберегти",
                                        icon=ft.Icons.SAVE,
                                        bgcolor="#2563eb",
                                        color="white",
                                        height=50,
                                        style=ft.ButtonStyle(
                                            shape=ft.RoundedRectangleBorder(
                                                radius=12
                                            )
                                        ),
                                        on_click=on_save
                                    )
                                ]
                            ),
                        ),

                        ft.Container(height=10),

                        ft.Container(
                            padding=15,
                            border_radius=16,
                            bgcolor="#e2e8f0",
                            content=ft.Row([
                                ft.Text(
                                    "ID",
                                    width=40,
                                    weight=ft.FontWeight.BOLD
                                ),

                                ft.Text(
                                    "Назва",
                                    expand=2,
                                    weight=ft.FontWeight.BOLD
                                ),

                                ft.Text(
                                    "Ціна",
                                    width=80,
                                    weight=ft.FontWeight.BOLD
                                ),

                                ft.Text(
                                    "Кількість",
                                    width=100,
                                    weight=ft.FontWeight.BOLD
                                ),

                                ft.Text(
                                    "Дії",
                                    width=100,
                                    weight=ft.FontWeight.BOLD
                                ),
                            ])
                        ),

                        rows,
                    ],
                    spacing=20,
                    scroll=ft.ScrollMode.AUTO
                )
            )
        ],
        bgcolor="#f5f6fa"
    )