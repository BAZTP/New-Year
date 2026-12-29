# Hola, 2027 ✦

Una página de celebración de Año Nuevo para despedir 2026 y recibir 2027.

- Cuenta regresiva hasta el 1 de enero de 2027 a las 00:00 en Ecuador continental (UTC−5).
- Fuegos artificiales interactivos con Canvas y celebración automática al llegar a medianoche.
- Un espacio para escribir, guardar localmente y compartir un deseo.
- Diseño adaptable y respeto por la preferencia de movimiento reducido.

## Uso

Abre `index.html` en el navegador. No requiere instalación, dependencias ni servidor.

Los deseos se almacenan exclusivamente en el navegador mediante `localStorage`. Las animaciones se generan directamente con JavaScript y no reproducen audio.

## Publicación con GitHub Pages

El workflow [Publicar Hola, 2027](.github/workflows/pages.yml) despliega exclusivamente `index.html` desde `main`.

1. Abre [Settings → Pages](https://github.com/BAZTP/New-Year/settings/pages).
2. En **Build and deployment → Source**, selecciona **GitHub Actions**.
3. Abre [Actions](https://github.com/BAZTP/New-Year/actions), selecciona **Publicar Hola, 2027** y pulsa **Run workflow** en `main`.
4. Una vez que el despliegue termine correctamente, consulta el enlace de Pages en el entorno `github-pages`. La dirección prevista es `https://baztp.github.io/New-Year/` (salvo un dominio personalizado).

Después de la primera publicación, los cambios de `index.html` en `main` activarán el workflow automáticamente.

**Nota sobre privacidad:** GitHub Pages puede alojar sitios desde repositorios privados si el plan de GitHub lo permite. La página publicada normalmente es pública aunque el repositorio continúe privado. En caso de no tener un plan compatible, puedes alojar solo `index.html` en otro servicio estático sin hacer público el código del repositorio.

[Documentación oficial de GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
