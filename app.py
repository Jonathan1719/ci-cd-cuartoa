from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="es">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<meta name="theme-color" content="#f6f7f1">
	<title>RUTA 00 | Taller de bicicletas urbanas</title>
	<meta name="description" content="Taller, alquiler y rutas para moverte por la ciudad en bicicleta.">
	<link rel="preconnect" href="https://fonts.googleapis.com">
	<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
	<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
	<style>
		:root {
			color-scheme: light;
			--paper: #f6f7f1;
			--ink: #18251f;
			--muted: #64716a;
			--green: #174b3b;
			--lime: #d7f36a;
			--coral: #ff765e;
			--line: #dce1d8;
			font-family: "DM Sans", sans-serif;
			color: var(--ink);
			background: var(--paper);
		}

		* { box-sizing: border-box; }
		html { scroll-behavior: smooth; }
		body { margin: 0; min-width: 320px; }
		a { color: inherit; }

		.topbar {
			width: min(1240px, calc(100% - 64px));
			min-height: 82px;
			margin: 0 auto;
			display: flex;
			align-items: center;
			justify-content: space-between;
			border-bottom: 1px solid var(--line);
		}

		.brand {
			display: inline-flex;
			align-items: center;
			gap: 10px;
			font: 700 19px/1 "Space Grotesk", sans-serif;
			text-decoration: none;
			letter-spacing: 0;
		}

		.brand-mark {
			display: grid;
			width: 30px;
			aspect-ratio: 1;
			place-items: center;
			border-radius: 50%;
			background: var(--lime);
			font-size: 15px;
		}

		.nav-links { display: flex; align-items: center; gap: 34px; }
		.nav-links a { font-size: 13px; font-weight: 600; text-decoration: none; }
		.nav-links a:hover { color: var(--green); }
		.nav-links .nav-cta { padding: 12px 17px; border: 1px solid var(--ink); border-radius: 3px; }

		.hero {
			width: min(1240px, calc(100% - 64px));
			min-height: 660px;
			margin: 0 auto;
			padding: 52px 0 64px;
			display: grid;
			grid-template-columns: 0.92fr 1.08fr;
			align-items: center;
			gap: clamp(40px, 7vw, 100px);
		}

		.hero-copy { animation: arrive 650ms ease-out both; }
		.eyebrow {
			display: flex;
			align-items: center;
			gap: 10px;
			margin: 0 0 25px;
			color: var(--green);
			font-size: 11px;
			font-weight: 700;
			letter-spacing: 0;
			text-transform: uppercase;
		}

		.eyebrow::before { width: 25px; height: 2px; background: var(--coral); content: ""; }
		h1 { margin: 0; font: 700 clamp(68px, 8vw, 112px)/0.88 "Space Grotesk", sans-serif; letter-spacing: 0; }
		h1 span { color: var(--green); }
		.hero-copy > p:not(.eyebrow) { max-width: 390px; margin: 27px 0 30px; color: var(--muted); font-size: 16px; line-height: 1.65; }

		.actions { display: flex; flex-wrap: wrap; align-items: center; gap: 20px; }
		.button {
			min-height: 48px;
			padding: 0 19px;
			display: inline-flex;
			align-items: center;
			justify-content: center;
			gap: 16px;
			border: 1px solid var(--green);
			border-radius: 3px;
			background: var(--green);
			color: white;
			font-size: 13px;
			font-weight: 700;
			text-decoration: none;
			transition: background 160ms ease, color 160ms ease, transform 160ms ease;
		}

		.button:hover { transform: translateY(-2px); background: var(--lime); color: var(--ink); }
		.text-link { font-size: 13px; font-weight: 700; text-decoration-thickness: 1px; text-underline-offset: 4px; }

		.hero-visual {
			position: relative;
			min-height: 480px;
			animation: arrive 750ms 100ms ease-out both;
		}

		.hero-visual::before {
			position: absolute;
			top: -18px;
			right: -18px;
			width: 38%;
			aspect-ratio: 1;
			background: var(--lime);
			content: "";
		}

		.hero-visual img {
			position: relative;
			width: 100%;
			height: 480px;
			display: block;
			object-fit: cover;
			object-position: center;
		}

		.photo-note {
			position: absolute;
			right: -1px;
			bottom: 0;
			width: min(250px, 70%);
			padding: 17px 19px;
			background: var(--coral);
			font: 600 14px/1.35 "Space Grotesk", sans-serif;
		}

		.photo-note small { display: block; margin-bottom: 5px; font: 700 10px/1.2 "DM Sans", sans-serif; text-transform: uppercase; }

		.services {
			padding: 43px max(32px, calc((100% - 1240px) / 2)) 48px;
			background: var(--green);
			color: white;
		}

		.services-head { display: flex; align-items: end; justify-content: space-between; gap: 24px; margin-bottom: 27px; }
		.services-head p { margin: 0; color: var(--lime); font-size: 11px; font-weight: 700; text-transform: uppercase; }
		.services-head h2 { margin: 8px 0 0; font: 600 30px/1.1 "Space Grotesk", sans-serif; }
		.service-list { display: grid; grid-template-columns: repeat(3, 1fr); border-top: 1px solid #ffffff50; }
		.service { min-height: 104px; padding: 20px 20px 0 0; display: flex; align-items: flex-start; gap: 15px; border-right: 1px solid #ffffff50; }
		.service + .service { padding-left: 22px; }
		.service:last-child { border-right: 0; }
		.service-number { color: var(--lime); font: 600 13px/1.4 "Space Grotesk", sans-serif; }
		.service h3 { margin: 0 0 6px; font: 600 16px/1.2 "Space Grotesk", sans-serif; }
		.service p { margin: 0; color: #d5e0d9; font-size: 12px; line-height: 1.5; }

		.contact {
			width: min(1240px, calc(100% - 64px));
			min-height: 104px;
			margin: 0 auto;
			display: flex;
			align-items: center;
			justify-content: space-between;
			gap: 24px;
		}

		.contact p { margin: 0; color: var(--muted); font-size: 13px; }
		.contact a { font-size: 13px; font-weight: 700; text-decoration-thickness: 1px; text-underline-offset: 4px; }

		@keyframes arrive { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
		@media (prefers-reduced-motion: reduce) { *, *::before, *::after { scroll-behavior: auto !important; animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; } }

		@media (max-width: 760px) {
			.topbar { width: calc(100% - 36px); min-height: 68px; }
			.nav-links { gap: 14px; }
			.nav-links a:not(.nav-cta) { display: none; }
			.nav-links .nav-cta { padding: 10px 12px; }
			.hero { width: calc(100% - 36px); min-height: auto; padding: 43px 0 56px; grid-template-columns: 1fr; gap: 35px; }
			.eyebrow { margin-bottom: 19px; }
			h1 { font-size: clamp(68px, 20vw, 100px); }
			.hero-copy > p:not(.eyebrow) { max-width: 430px; margin: 20px 0 23px; font-size: 15px; }
			.hero-visual { min-height: 310px; margin: 0 10px 0 0; }
			.hero-visual img { height: min(68vw, 390px); min-height: 270px; }
			.hero-visual::before { top: -10px; right: -10px; }
			.services { padding: 36px 18px 34px; }
			.services-head { align-items: start; }
			.services-head h2 { font-size: 25px; }
			.service-list { grid-template-columns: 1fr; }
			.service, .service + .service { min-height: 84px; padding: 17px 0; border-right: 0; border-bottom: 1px solid #ffffff50; }
			.service:last-child { border-bottom: 0; }
			.contact { width: calc(100% - 36px); min-height: 90px; }
		}

		@media (max-width: 420px) {
			.actions { gap: 14px; }
			.button { padding: 0 14px; gap: 9px; }
			.services-head { display: block; }
			.services-head p { margin-bottom: 8px; }
			.contact { align-items: flex-start; flex-direction: column; justify-content: center; gap: 8px; padding: 17px 0; }
		}
	</style>
</head>
<body>
	<header class="topbar">
		<a class="brand" href="#inicio" aria-label="RUTA 00, inicio"><span class="brand-mark" aria-hidden="true">↗</span> RUTA 00</a>
		<nav class="nav-links" aria-label="Navegación principal">
			<a href="#servicios">Servicios</a>
			<a href="#contacto">Contacto</a>
			<a class="nav-cta" href="#servicios">Encuentra tu ruta <span aria-hidden="true">→</span></a>
		</nav>
	</header>

	<main>
		<section class="hero" id="inicio">
			<div class="hero-copy">
				<p class="eyebrow">Taller · Alquiler · Rutas</p>
				<h1>RUTA<br><span>00</span></h1>
				<p>La ciudad se siente distinta sobre dos ruedas. Ponemos tu bici a punto y te ayudamos a encontrar el camino.</p>
				<div class="actions">
					<a class="button" href="#servicios">Muévete con nosotros <span aria-hidden="true">→</span></a>
					<a class="text-link" href="#contacto">Ven a conocernos</a>
				</div>
			</div>
			<div class="hero-visual">
				<img src="https://images.unsplash.com/photo-1485965120184-e220f721d03e?auto=format&fit=crop&w=1400&q=85" alt="Bicicleta urbana lista para salir a recorrer la ciudad">
				<div class="photo-note"><small>Tu próxima aventura</small>Empieza a una pedalada de aquí.</div>
			</div>
		</section>

		<section class="services" id="servicios">
			<div class="services-head">
				<div><p>Todo empieza aquí</p><h2>Una bici. Muchas posibilidades.</h2></div>
			</div>
			<div class="service-list">
				<article class="service"><span class="service-number">01</span><div><h3>Taller de confianza</h3><p>Mantenimiento y ajustes para que cada trayecto vaya suave.</p></div></article>
				<article class="service"><span class="service-number">02</span><div><h3>Alquiler fácil</h3><p>Elige tu bici y descubre la ciudad a tu propio ritmo.</p></div></article>
				<article class="service"><span class="service-number">03</span><div><h3>Rutas locales</h3><p>Calles tranquilas, buenas vistas y paradas que valen la pena.</p></div></article>
			</div>
		</section>
	</main>

	<footer class="contact" id="contacto">
		<p>¿Listo para salir? Pasa por el taller y arrancamos.</p>
		<a href="mailto:hola@ruta00.example">hola@ruta00.example <span aria-hidden="true">↗</span></a>
	</footer>
</body>
</html>"""


@app.get("/")
def home():
		return render_template_string(PAGE)


if __name__ == "__main__":
		app.run(host="127.0.0.1", port=5000, debug=True)
