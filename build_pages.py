# Script auxiliar: regenera las páginas HTML con cabecera/pie iguales. (No es necesario para publicar el sitio.)
import re
HEAD = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} · JJCC Perú Group</title>
    <meta name="description" content="Diseño, confección y personalización de productos textiles para marcas, empresas e instituciones.">
    <meta name="theme-color" content="#E6DCFF">
    <link rel="stylesheet" href="assets/css/styles.css">
    <link rel="shortcut icon" href="assets/img/favicon.ico" type="image/x-icon">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.3.1/css/all.min.css" integrity="sha512-QeR2VH+lsBE5LSAe1Q5EnTBbe7XTBubt8dG93Y7gidSgdMCr8nVqKcfKAMyN96SV8KDbZVTDXChatu5G2KQGzg==" crossorigin="anonymous" referrerpolicy="no-referrer">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
</head>
<body>
    <header class="topbar">
        <div class="container topbar-flex">
            <div class="topbar-contacto">
                <a href="tel:+51938700831"><i class="fa-solid fa-phone"></i> +51 938 700 831</a>
                <a href="mailto:ventas@jjccperugroup.com"><i class="fa-solid fa-envelope"></i> ventas@jjccperugroup.com</a>
            </div>
            <div class="topbar-redes">
                <a target="_blank" rel="noopener" href="https://jjccperugroup.com"><i class="fa-solid fa-globe"></i> jjccperugroup.com</a>
                <a target="_blank" rel="noopener" href="https://api.whatsapp.com/send?phone=51938700831&text=Hola, deseo cotizar productos textiles." aria-label="WhatsApp"><i class="fa-brands fa-whatsapp fa-lg"></i></a>
            </div>
        </div>
    </header>
    <header class="cabecera">
        <div class="container header-flex">
            <div class="header-logo"><a href="index.html" title="Ir a Inicio"><img src="assets/img/logo_oftalmisalud.png" alt="JJCC Perú Group" width="200"></a></div>
            <nav class="header-menu">
{nav}
            </nav>
            <div class="header-acciones">
                <button type="button" class="cart-btn" data-cart-open aria-label="Abrir carrito"><i class="fa-solid fa-bag-shopping"></i><span class="cart-count">0</span></button>
                <button type="button" class="header-toggle" aria-label="Menú"><i class="fa-solid fa-bars"></i></button>
            </div>
        </div>
    </header>
"""
FOOT = """
    <footer class="pie">
        <div class="container">
            <div class="pie-grid">
                <div><img src="assets/img/logo_oftalmisalud.png" alt="JJCC Perú Group"><p>Más de veinte años haciendo realidad productos textiles para marcas, empresas e instituciones.</p></div>
                <div><h4>Navegación</h4><a href="index.html">Inicio</a><a href="nosotros.html">Nosotros</a><a href="servicios.html">Catálogo</a><a href="tecnicas.html">Técnicas y mínimos</a><a href="carrito.html">Carrito</a></div>
                <div><h4>Contáctanos</h4><a href="mailto:ventas@jjccperugroup.com">ventas@jjccperugroup.com</a><a href="tel:+51936126883">+51 936 126 883</a><a href="tel:+51938700831">+51 938 700 831</a><a target="_blank" rel="noopener" href="https://jjccperugroup.com">jjccperugroup.com</a></div>
            </div>
            <p class="copy">&copy; 2026 JJCC Perú Group · Todos los derechos reservados</p>
        </div>
    </footer>
    <a href="#" class="scroll-up" aria-label="Subir"><i class="fa-solid fa-angle-up"></i></a>
    <script src="assets/js/cart.js"></script>
    <script src="assets/js/main.js"></script>
</body>
</html>
"""
MENU = [("index.html","Inicio"),("nosotros.html","Nosotros"),("servicios.html","Catálogo"),("tecnicas.html","Técnicas"),("contactanos.html","Contáctanos")]
def page(fname, title, body):
    nav = "\n".join(f'                <a href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{t}</a>' for h,t in MENU)
    open(fname,"w",encoding="utf-8").write(HEAD.format(title=title,nav=nav)+body+FOOT)

def titulo(h, sub):
    return f'<section class="page-title"><div class="container"><h1>{h}</h1><p>{sub}</p><nav><a href="index.html">Inicio</a> / {h}</nav></div></section>'

PASOS = """<div class="pasos">
<article class="paso"><h3>Entendemos tu marca</h3><p>Conocemos tu marca y sus necesidades.</p></article>
<article class="paso"><h3>Te asesoramos</h3><p>Te ayudamos a elegir el producto y la técnica ideales.</p></article>
<article class="paso"><h3>Producimos</h3><p>Materializamos tus ideas y diseños.</p></article>
<article class="paso"><h3>Acabado y calidad</h3><p>Revisamos cada detalle con control de calidad.</p></article></div>"""
CLIENTES = "".join(f'<span class="chip">{c}</span>' for c in ["Empresas","Emprendimientos","Eventos","Cafeterías","Bandas","Artistas","Marcas de ropa","Startups","Cervecerías","Gimnasios","Comunidades","Creadores de contenido","Universidades y proyectos","Restaurantes"])

# ---------- INICIO ----------
page("index.html","Inicio", f"""
    <section class="hero">
        <div class="container hero-flex">
            <div>
                <span class="etiqueta">Brochure corporativo</span>
                <h1>Más de veinte años haciendo realidad productos textiles</h1>
                <p>Soluciones textiles para empresas: diseño, confección y personalización para entornos corporativos, emprendimientos, eventos e instituciones.</p>
                <div class="hero-botones"><a class="boton" href="servicios.html"><i class="fa-solid fa-shirt"></i> Ver catálogo</a><a class="boton suave" href="contactanos.html">Cotizar</a></div>
            </div>
            <div class="hero-collage" aria-hidden="true">
                <img src="assets/img/tote.svg" alt=""><img src="assets/img/cap.svg" alt=""><img src="assets/img/polo.svg" alt="">
            </div>
        </div>
    </section>
    <section id="catalogo">
        <div class="container">
            <div class="titulos-seccion"><p class="sobre">Catálogo</p><h2>El merch de tu marca conecta y construye comunidad</h2><p>Elige tu producto, la técnica y la cantidad. Agrégalo al carrito y pide tu cotización.</p></div>
            <div class="productos-grid" data-catalogo="6"></div>
            <p class="nota-precios">Precios referenciales por unidad. El valor final se confirma en la cotización.</p>
        </div>
    </section>
    <section class="fondo-blanco">
        <div class="container">
            <div class="titulos-seccion"><p class="sobre">Nuestro proceso</p><h2>De la idea al producto final</h2></div>
            {PASOS}
        </div>
    </section>
    <section>
        <div class="container">
            <div class="titulos-seccion"><p class="sobre">Clientes</p><h2>Proyectos para empresas e instituciones</h2></div>
            <div class="chips">{CLIENTES}</div>
        </div>
    </section>
    <div class="container banda-wrap"><div class="banda"><h2>¿Listo para crear el merch de tu marca?</h2><p>Pedido mínimo desde 12 unidades en bordado y 30 en serigrafía.</p><a class="boton whatsapp" target="_blank" rel="noopener" href="https://api.whatsapp.com/send?phone=51938700831&text=Hola, deseo cotizar productos textiles."><i class="fa-brands fa-whatsapp"></i> Cotizar por WhatsApp</a></div></div>
""")

# ---------- NOSOTROS ----------
page("nosotros.html","Nosotros", titulo("Nosotros","Conoce a JJCC Perú Group") + f"""
    <section><div class="container dos-col">
        <div><p class="sobre" style="color:var(--lila-fuerte);font-weight:600;letter-spacing:2px;font-size:14px">SOBRE NOSOTROS</p>
            <h2>Más de veinte años haciendo realidad productos textiles</h2>
            <p style="margin-top:14px">Somos una empresa de soluciones textiles para empresas. Diseñamos, confeccionamos y personalizamos productos para entornos corporativos, emprendimientos, eventos e instituciones.</p>
            <ul class="lista-check"><li>Totebags, calendarios de tela y bandanas</li><li>Gorras, bucket hats y polos</li><li>Serigrafía, sublimado y bordado DTF</li><li>Full Service Custom desde 30 unidades</li></ul>
            <a class="boton" style="margin-top:18px" href="servicios.html">Ver catálogo</a></div>
        <div class="ilustra"><img src="assets/img/tote.svg" alt=""><img src="assets/img/cap.svg" alt=""><img src="assets/img/bandana.svg" alt=""><img src="assets/img/polo.svg" alt=""></div>
    </div></section>
    <section class="fondo-blanco"><div class="container"><div class="titulos-seccion"><p class="sobre">Nuestro proceso</p><h2>Así trabajamos contigo</h2></div>{PASOS}</div></section>
    <section><div class="container"><div class="titulos-seccion"><p class="sobre">Clientes</p><h2>Con quiénes trabajamos</h2></div><div class="chips">{CLIENTES}</div></div></section>
""")

# ---------- CATÁLOGO ----------
page("servicios.html","Catálogo", titulo("Catálogo","Elige, personaliza y agrega a tu carrito") + """
    <section><div class="container">
        <div class="productos-grid" data-catalogo></div>
        <p class="nota-precios">Precios referenciales por unidad. Mínimos: bordado DTF 12 u. · serigrafía 30 u. por diseño. El valor final se confirma en la cotización.</p>
    </div></section>
""")

# ---------- TÉCNICAS ----------
page("tecnicas.html","Técnicas y mínimos", titulo("Técnicas y mínimos","Bordado, serigrafía y sublimado para cada pedido") + """
    <section><div class="container">
        <div class="titulos-seccion"><p class="sobre">Técnicas</p><h2>Cantidades mínimas por técnica</h2></div>
        <div class="tabla-wrap"><table class="tabla"><thead><tr><th>Técnica</th><th>Mínimo</th></tr></thead><tbody>
            <tr><td>Bordado DTF</td><td>12 unidades</td></tr>
            <tr><td>Serigrafía de 1–2 colores</td><td>30 unidades por diseño</td></tr>
            <tr><td>Serigrafía de 3–5 colores</td><td>100 unidades por diseño</td></tr>
        </tbody></table></div>
        <p class="nota-precios">Ubicaciones de logo o insignia en formatos A3 y A4.</p>
    </div></section>
    <section class="fondo-blanco"><div class="container">
        <div class="titulos-seccion"><p class="sobre">Servicios</p><h2>Full Service y gran escala</h2></div>
        <div class="tarjetas">
            <article class="tarjeta"><h3>Full Service Custom</h3><p class="grande">Desde 30 u.</p><p>Productos con medidas, materiales, estampados, sublimados, bordados y detalles especiales. Drill 100% algodón, corduroy, lona y taslán.</p></article>
            <article class="tarjeta"><h3>Bordado a gran escala</h3><p class="grande">12 a +1000 u.</p><p>Por diseño, con acabado profesional en gorras, polos y más.</p></article>
            <article class="tarjeta"><h3>Serigrafía a gran escala</h3><p class="grande">30 a +10 000 u.</p><p>Por diseño, ideal para eventos, marcas y activaciones.</p></article>
        </div>
        <div style="text-align:center;margin-top:34px"><a class="boton" href="servicios.html"><i class="fa-solid fa-cart-plus"></i> Armar mi pedido</a></div>
    </div></section>
""")

# ---------- CONTACTO ----------
page("contactanos.html","Contáctanos", titulo("Contáctanos","Cuéntanos tu proyecto y te cotizamos") + """
    <section><div class="container contacto-grid">
        <div class="contacto-datos">
            <a class="dato" target="_blank" rel="noopener" href="https://jjccperugroup.com"><i class="fa-solid fa-globe"></i><span><small>Web</small>jjccperugroup.com</span></a>
            <a class="dato" href="mailto:ventas@jjccperugroup.com"><i class="fa-solid fa-envelope"></i><span><small>Correo</small>ventas@jjccperugroup.com</span></a>
            <a class="dato" href="tel:+51936126883"><i class="fa-solid fa-phone"></i><span><small>Teléfono</small>+51 936 126 883</span></a>
            <a class="dato" target="_blank" rel="noopener" href="https://api.whatsapp.com/send?phone=51938700831"><i class="fa-brands fa-whatsapp"></i><span><small>WhatsApp</small>+51 938 700 831</span></a>
        </div>
        <form class="form-card" id="formContacto">
            <h2>Escríbenos</h2>
            <div class="form-grid">
                <div><label for="n">Nombre</label><input id="n" name="nombre" required></div>
                <div><label for="e">Empresa / marca</label><input id="e" name="empresa"></div>
                <div><label for="t">Teléfono</label><input id="t" name="telefono" type="tel"></div>
                <div><label for="c">Correo</label><input id="c" name="correo" type="email"></div>
                <div class="full"><label for="m">Mensaje</label><textarea id="m" name="mensaje" rows="4" required></textarea></div>
            </div>
            <button class="boton whatsapp" type="submit"><i class="fa-brands fa-whatsapp"></i> Enviar por WhatsApp</button>
        </form>
    </div></section>
""")

# ---------- CARRITO ----------
page("carrito.html","Carrito", titulo("Carrito","Revisa tu pedido y solicita la cotización") + """
    <section><div class="container carrito-grid">
        <div id="carritoPagina"></div>
        <aside class="resumen">
            <h3>Resumen del pedido</h3>
            <div class="fila"><span>Unidades</span><span id="resUnidades">0</span></div>
            <div class="fila total"><span>Total referencial</span><span id="resTotal"></span></div>
            <p class="aviso-min" style="margin-top:14px">Los precios son referenciales. Confirmamos el valor final contigo por WhatsApp.</p>
            <form id="formPedido"><div class="form-grid">
                <div><label for="pn">Nombre</label><input id="pn" name="nombre" required></div>
                <div><label for="pe">Empresa / marca</label><input id="pe" name="empresa"></div>
                <div><label for="pt">Notas (colores, logo, plazos)</label><textarea id="pt" name="notas" rows="3"></textarea></div>
            </div>
            <button class="boton whatsapp" type="submit" style="width:100%;justify-content:center"><i class="fa-brands fa-whatsapp"></i> Solicitar cotización</button></form>
            <button class="boton suave pequeno" style="margin-top:10px;width:100%;justify-content:center" onclick="vaciar()">Vaciar carrito</button>
            <p class="aviso" style="margin-top:12px"><a href="servicios.html">← Seguir viendo el catálogo</a></p>
        </aside>
    </div></section>
""")
