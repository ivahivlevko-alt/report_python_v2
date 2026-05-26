import flet as ft


from src.models.product_store import (
    load_products,
    add_product,
    delete_product,
    update_product
)


def admin_view(page: ft.Page):

    page.bgcolor = "#f8fafc"

    edit_id = None

    field_style = dict(
        border_radius=8,
        filled=True,
        bgcolor="white",
        border_color="#e2e8f0",
        focused_border_color="#3b82f6",
        label_style=ft.TextStyle(color="#94a3b8"),
        text_style=ft.TextStyle(color="#1e293b"),
        cursor_color="#3b82f6",
    )

    name_field  = ft.TextField(label="Назва",     width=200, **field_style)
    price_field = ft.TextField(label="Ціна",      width=120, **field_style)
    count_field = ft.TextField(label="Кількість", width=120, **field_style)

    rows = ft.Column(spacing=8)

    def on_delete(product_id):
        delete_product(product_id)
        update_products()
        page.update()

    def on_edit(item):
        nonlocal edit_id
        edit_id = item["id"]
        name_field.value  = item["name"]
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
                int(count_field.value),
            )
        else:
            update_product(edit_id, name_field.value, price_field.value, count_field.value)
            edit_id = None
        name_field.value  = ""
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
                    padding=ft.padding.symmetric(horizontal=16, vertical=12),
                    border_radius=10,
                    bgcolor="white",
                    border=ft.border.all(1, "#e2e8f0"),
                    content=ft.Row(
                        [
                            ft.Text(
                                str(item["id"]),
                                width=40,
                                weight=ft.FontWeight.BOLD,
                                color="#94a3b8",
                                size=13,
                            ),

                            ft.Text(
                                item["name"],
                                expand=2,
                                weight=ft.FontWeight.W_600,
                                color="#1e293b",
                                size=14,
                            ),

                            ft.Text(
                                f"₴ {item['price']}",
                                width=90,
                                color="#3b82f6",
                                weight=ft.FontWeight.W_500,
                                size=13,
                            ),

                            ft.Container(
                                width=80,
                                padding=ft.padding.symmetric(horizontal=10, vertical=5),
                                border_radius=6,
                                bgcolor="#f0fdf4",
                                content=ft.Text(
                                    str(item["count"]),
                                    text_align=ft.TextAlign.CENTER,
                                    color="#16a34a",
                                    weight=ft.FontWeight.BOLD,
                                    size=13,
                                ),
                            ),

                            ft.Row(
                                [
                                    ft.IconButton(
                                        icon=ft.Icons.EDIT_OUTLINED,
                                        icon_color="#3b82f6",
                                        icon_size=18,
                                        tooltip="Редагувати",
                                        on_click=lambda e, i=item: on_edit(i),
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE_OUTLINE,
                                        icon_color="#ef4444",
                                        icon_size=18,
                                        tooltip="Видалити",
                                        on_click=lambda e, pid=item["id"]: on_delete(pid),
                                    ),
                                ],
                                width=100,
                                spacing=0,
                            ),
                        ],
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                )
            )

        page.update()

    update_products()

    return ft.View(
        route="/admin",
        bgcolor="#f8fafc",
        controls=[
            ft.AppBar(
                title=ft.Text(
                    "Адмін панель",
                    weight=ft.FontWeight.BOLD,
                    color="#1e293b",
                ),
                bgcolor="white",
                center_title=True,
                elevation=0,
            ),

            ft.Container(
                padding=ft.padding.symmetric(horizontal=24, vertical=20),
                expand=True,
                content=ft.Column(
                    [
                        ft.Text(
                            "📦 Склад товарів",
                            size=22,
                            weight=ft.FontWeight.BOLD,
                            color="#1e293b",
                        ),

                        # Form card
                        ft.Container(
                            padding=ft.padding.symmetric(horizontal=20, vertical=16),
                            border_radius=12,
                            bgcolor="white",
                            border=ft.border.all(1, "#e2e8f0"),
                            content=ft.Row(
                                [
                                    name_field,
                                    price_field,
                                    count_field,
                                    ft.ElevatedButton(
                                        "Зберегти",
                                        icon=ft.Icons.SAVE_OUTLINED,
                                        bgcolor="#3b82f6",
                                        color="white",
                                        height=48,
                                        elevation=0,
                                        style=ft.ButtonStyle(
                                            shape=ft.RoundedRectangleBorder(radius=8),
                                        ),
                                        on_click=on_save,
                                    ),
                                ],
                                spacing=12,
                                wrap=True,
                            ),
                        ),

                        # Table header
                        ft.Container(
                            padding=ft.padding.symmetric(horizontal=16, vertical=10),
                            border_radius=8,
                            bgcolor="#f1f5f9",
                            content=ft.Row([
                                ft.Text("ID",        width=40,  weight=ft.FontWeight.BOLD, color="#64748b", size=12),
                                ft.Text("Назва",     expand=2,  weight=ft.FontWeight.BOLD, color="#64748b", size=12),
                                ft.Text("Ціна",      width=90,  weight=ft.FontWeight.BOLD, color="#64748b", size=12),
                                ft.Text("Кількість", width=80,  weight=ft.FontWeight.BOLD, color="#64748b", size=12),
                                ft.Text("Дії",       width=100, weight=ft.FontWeight.BOLD, color="#64748b", size=12),
                            ]),
                        ),

                        rows,
                    ],
                    spacing=16,
                    scroll=ft.ScrollMode.AUTO,
                ),
            ),
        ],
    )