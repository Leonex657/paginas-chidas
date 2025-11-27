import flet as ft

# ========= TUS PROYECTOS (Versión GitHub) =========
PROJECTS = [
    {
        "nombre": "Galeria de presentacion para John Von",
        "url": "https://galeriafinall.onrender.com",
        "desc": "Galeria con videos vivientes de John Von, explicando su arquitectura",
        "img": "https://raw.githubusercontent.com/Leonex657/abp/refs/heads/main/jon.jpg",
    },
    {
        "nombre": "Quizz interactivo de la arquitectura John Von",
        "url": "https://verdeee-pagina.vercel.app/",
        "desc": "Cuestionario interactivo donde pondremos a prueba la atencion propuesta en la galeria",
        "img": "https://raw.githubusercontent.com/Leonex657/abp/refs/heads/main/meme2.jpg",
    },
    {
        "nombre": "Rompecabezas de la arquitectura de John Von",
        "url": "https://rompecabezas-pagina-oficial-u97n.vercel.app/",
        "desc": "Rompecabezas para colorcar el funcionamiento de la arquitectura de John Von",
        "img": "https://raw.githubusercontent.com/Leonex657/abp/refs/heads/main/pieza.jpg",
    },
    {
        "nombre": "Maqueta digital de la placa madre",
        "url": "https://www.tinkercad.com/things/bGdAVL5JMqK-placa-madre/edit?returnTo=https%3A%2F%2Fwww.tinkercad.com%2Fdashboard",
        "desc": "Maqueta de la placa madre con descripcion de esta misma",
        "img": "https://raw.githubusercontent.com/Leonex657/abp/refs/heads/main/placamadre.jpg",
    },
    
]

# Imagen por defecto (por si alguna no carga)
PLACEHOLDER = "https://i.ibb.co/3dgJv0j/placeholder-16x9.png"


# ---------- TARJETA DE PROYECTO ----------
def make_card(p: dict, page: ft.Page) -> ft.Container:
    title = ft.Text(p["nombre"], size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_400)
    desc = ft.Text(p["desc"], size=13, color=ft.Colors.WHITE70, max_lines=3, overflow=ft.TextOverflow.ELLIPSIS)
    img_url = p.get("img") or PLACEHOLDER

    preview = ft.Container(
        content=ft.Image(src=img_url, height=180, fit=ft.ImageFit.COVER, border_radius=12),
        border_radius=12,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )

    open_btn = ft.ElevatedButton(
        "🔗 Ver en GitHub",
        on_click=lambda e, url=p["url"]: page.launch_url(url),
        bgcolor=ft.Colors.CYAN_500,
        color="black",
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10), padding=14),
    )

    return ft.Container(
        content=ft.Column([preview, title, desc, open_btn], spacing=10),
        padding=12,
        bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.WHITE),
        border_radius=16,
    )


# ---------- APLICACIÓN PRINCIPAL ----------
def main(page: ft.Page):
    page.title = "Galería de proyectos ABP (GitHub)"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0d0d0d"
    page.padding = 24

    header = ft.Row(
        [
            ft.Text("🚀 Galería de proyectos ABP", size=28, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_300),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    grid = ft.ResponsiveRow(run_spacing=16, spacing=16)
    for p in PROJECTS:
        grid.controls.append(
            ft.Container(content=make_card(p, page), col={"xs": 12, "sm": 6, "md": 4, "lg": 3})
        )

    footer = ft.Text(
        "Proyecto académico — Leonex657 (ABP Código Chido)",
        size=12,
        color=ft.Colors.WHITE38,
        italic=True,
        text_align=ft.TextAlign.CENTER,
    )

    page.add(
        ft.Column(
            [header, ft.Container(height=20), grid, ft.Container(height=8), footer],
            expand=True,
            scroll=ft.ScrollMode.AUTO,
        )
    )


ft.app(target=main, view=ft.AppView.WEB_BROWSER)