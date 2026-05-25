import flet as ft
from flet import Colors

from src.models.product_store import load_products, save_products
from src.models.sales_store import load_sales, add_sale


def cashier_view(page: ft.Page):

    page.bgcolor = "#f5f7fa"

    cart = []
    payment_method = "cash"

    product_dropdown = ft.Dropdown(
        width=350,
        label="Товар",
        border_radius=12,
        filled=True,
        bgcolor="white"
    )

    count_field = ft.TextField(
        label="К-сть",
        width=100,
        border_radius=12,
        filled=True,
        bgcolor="white"
    )

    cart_view = ft.Column(spacing=10)
    sales_view = ft.Column(spacing=6)

    total_text = ft.Text(
        "Разом: 0.00 грн",
        size=24,
        weight=ft.FontWeight.BOLD,
        color="#1b5e20"
    )

    payment_ui = ft.RadioGroup(
        content=ft.Container(
            padding=10,
            border_radius=12,
            bgcolor="white",
            content=ft.Row([
                ft.Radio(value="cash", label="💵 Готівка"),
                ft.Radio(value="card", label="💳 Карта"),
            ])
        ),
        value="cash"
    )

    def on_payment_change(e):
        nonlocal payment_method
        payment_method = payment_ui.value

    payment_ui.on_change = on_payment_change

    # ---------------- PRODUCTS ----------------
    def load_dropdown():
        products = load_products()

        product_dropdown.options = [
            ft.dropdown.Option(
                f'{p["id"]} - {p["name"]} (залишок: {p["count"]})'
            )
            for p in products
        ]

        page.update()

    # ---------------- TOTAL ----------------
    def update_total():
        total = sum(i["price"] * i["count"] for i in cart)
        total_text.value = f"Разом: {total:.2f} грн"
        page.update()

    # ---------------- CART ----------------
    def render_cart():
        cart_view.controls.clear()

        if not cart:
            cart_view.controls.append(
                ft.Container(
                    padding=20,
                    border_radius=15,
                    bgcolor="white",
                    content=ft.Text(
                        "Кошик порожній",
                        color="grey"
                    )
                )
            )

        for i, item in enumerate(cart):
            cart_view.controls.append(
                ft.Container(
                    padding=15,
                    border_radius=15,
                    bgcolor="white",
                    shadow=ft.BoxShadow(
                        blur_radius=8,
                        color="#dcdcdc",
                        offset=ft.Offset(0, 2)
                    ),
                    content=ft.Row([
                        ft.Column(
                            [
                                ft.Text(
                                    item["name"],
                                    size=16,
                                    weight=ft.FontWeight.BOLD
                                ),
                                ft.Text(
                                    f'{item["price"]} грн',
                                    color="grey"
                                )
                            ],
                            expand=2
                        ),

                        ft.Container(
                            padding=8,
                            border_radius=10,
                            bgcolor="#e8f5e9",
                            content=ft.Text(
                                f'x{item["count"]}',
                                weight=ft.FontWeight.BOLD,
                                color="#2e7d32"
                            )
                        ),

                        ft.IconButton(
                            icon=ft.Icons.DELETE_OUTLINE,
                            icon_color="red",
                            tooltip="Видалити",
                            on_click=lambda e, idx=i: remove_item(idx)
                        )
                    ])
                )
            )

        update_total()

    # ---------------- ADD ----------------
    def add_to_cart(e):

        if not product_dropdown.value or not count_field.value:
            return

        pid = int(product_dropdown.value.split(" - ")[0])
        qty = int(count_field.value)

        products = load_products()

        for p in products:
            if p["id"] == pid:

                if p["count"] < qty:
                    return

                for item in cart:
                    if item["id"] == pid:
                        item["count"] += qty
                        break
                else:
                    cart.append({
                        "id": p["id"],
                        "name": p["name"],
                        "price": p["price"],
                        "count": qty
                    })

        count_field.value = ""
        render_cart()

    # ---------------- REMOVE ----------------
    def remove_item(index):
        cart.pop(index)
        render_cart()

    # ---------------- SELL ----------------
    def sell_all(e):

        if not cart:
            return

        def confirm_sell(e):
            products = load_products()

            for item in cart:
                for p in products:
                    if p["id"] == item["id"]:
                        p["count"] -= item["count"]
                        add_sale(
                            p["name"],
                            p["price"],
                            item["count"],
                            payment_method
                        )

            save_products(products)
            cart.clear()

            dlg.open = False
            page.update()

            render_cart()
            load_dropdown()
            load_sales_ui()

        def cancel_sell(e):
            dlg.open = False
            page.update()

        total = sum(i["price"] * i["count"] for i in cart)

        dlg = ft.AlertDialog(
            modal=True,
            title=ft.Text("🧾 Підтвердження продажу", weight=ft.FontWeight.BOLD),
            content=ft.Column(
                controls=[
                    ft.Text("Товари до продажу:", weight=ft.FontWeight.BOLD, size=14),
                    *[
                        ft.Container(
                            padding=ft.padding.symmetric(vertical=4),
                            content=ft.Row([
                                ft.Text(item["name"], expand=True),
                                ft.Text(
                                    f'x{item["count"]}',
                                    color="#2e7d32",
                                    weight=ft.FontWeight.BOLD,
                                    width=40
                                ),
                                ft.Text(
                                    f'{item["price"] * item["count"]:.2f} грн',
                                    color="grey",
                                    width=90,
                                    text_align=ft.TextAlign.RIGHT
                                ),
                            ])
                        )
                        for item in cart
                    ],
                    ft.Divider(),
                    ft.Row([
                        ft.Text("Разом:", weight=ft.FontWeight.BOLD),
                        ft.Text(
                            f"{total:.2f} грн",
                            weight=ft.FontWeight.BOLD,
                            color="#1b5e20"
                        )
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ],
                tight=True,
                spacing=4,
                width=350,
            ),
            actions=[
                ft.TextButton(
                    "Скасувати",
                    on_click=cancel_sell,
                    style=ft.ButtonStyle(color="red")
                ),
                ft.Button(
                    "Продати все",
                    bgcolor="#2e7d32",
                    color="white",
                    on_click=confirm_sell,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=10)
                    )
                ),
            ],
            actions_alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        )

        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    # ---------------- SALES ----------------
    def load_sales_ui():
        sales_view.controls.clear()

        sales = load_sales()

        for s in sales:

            icon = "💵" if s.get("payment") == "cash" else "💳"

            sales_view.controls.append(
                ft.Container(
                    padding=12,
                    border_radius=12,
                    bgcolor="white",
                    content=ft.Row([
                        ft.Text(icon, size=20),

                        ft.Column(
                            [
                                ft.Text(
                                    s['product'],
                                    weight=ft.FontWeight.BOLD
                                ),
                                ft.Text(
                                    f"{s['price']} грн x {s['count']}",
                                    color="grey"
                                )
                            ]
                        )
                    ])
                )
            )

        page.update()

    load_dropdown()
    load_sales_ui()

    return ft.View(
        route="/cashier",
        controls=[

            ft.AppBar(
                title=ft.Text(
                    "Каса",
                    weight=ft.FontWeight.BOLD,
                    color=Colors.WHITE
                ),
                bgcolor="#2e7d32",
                center_title=True
            ),

            ft.Container(
                expand=True,
                padding=25,
                content=ft.Column(
                    scroll=ft.ScrollMode.AUTO,
                    spacing=20,
                    controls=[

                        ft.Container(
                            padding=20,
                            border_radius=20,
                            bgcolor="white",
                            shadow=ft.BoxShadow(
                                blur_radius=10,
                                color="#d9d9d9",
                                offset=ft.Offset(0, 3)
                            ),
                            content=ft.Column(
                                [
                                    ft.Text(
                                        "🧾 Чек",
                                        size=28,
                                        weight=ft.FontWeight.BOLD
                                    ),

                                    ft.Row([
                                        product_dropdown,
                                        count_field,

                                        ft.Button(
                                            "Додати",
                                            icon=ft.Icons.ADD,
                                            bgcolor="#43a047",
                                            color="white",
                                            height=50,
                                            style=ft.ButtonStyle(
                                                shape=ft.RoundedRectangleBorder(
                                                    radius=12
                                                )
                                            ),
                                            on_click=add_to_cart
                                        )
                                    ]),

                                    ft.Divider(),

                                    ft.Text(
                                        "🛒 Кошик",
                                        size=20,
                                        weight=ft.FontWeight.BOLD
                                    ),

                                    cart_view,

                                    total_text,

                                    ft.Divider(),

                                    ft.Text(
                                        "💳 Оплата",
                                        size=18,
                                        weight=ft.FontWeight.BOLD
                                    ),

                                    payment_ui,

                                    ft.Button(
                                        "Продати все",
                                        bgcolor="#2e7d32",
                                        color="white",
                                        icon=ft.Icons.SHOPPING_CART,
                                        height=55,
                                        style=ft.ButtonStyle(
                                            shape=ft.RoundedRectangleBorder(
                                                radius=15
                                            )
                                        ),
                                        on_click=sell_all
                                    ),
                                ]
                            )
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
                            content=ft.Column(
                                [
                                    ft.Text(
                                        "📜 Історія продажів",
                                        size=22,
                                        weight=ft.FontWeight.BOLD
                                    ),

                                    sales_view
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )