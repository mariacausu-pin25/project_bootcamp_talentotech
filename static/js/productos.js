// Cargar catálogo desde JSON
fetch("../data/catalogo.json")
    .then(response => response.json())
    .then(data => {
        mostrarProductos(data);
    })
    .catch(error => console.error("Error cargando catálogo:", error));

// Mostrar productos según categoría
function mostrarProductos(catalogo) {

    const contenedor = document.getElementById("contenedor-productos");

    // Detectamos la categoría según el nombre del HTML
    let categoriaActual = "";

    if (window.location.pathname.includes("arena")) categoriaActual = "Arena";
    if (window.location.pathname.includes("comida")) categoriaActual = "Comida";
    if (window.location.pathname.includes("juguete")) categoriaActual = "Juguetes";
    if (window.location.pathname.includes("medicamento")) categoriaActual = "Medicamentos";

    const filtrados = catalogo.filter(p => p.Categoria === categoriaActual);

    contenedor.innerHTML = ""; // limpiar

    filtrados.forEach(prod => {
        const card = document.createElement("div");
        card.classList.add("producto-card");

        card.innerHTML = `
            <img src="../static/fotos/${prod.Imagen}" alt="${prod.Descripción}">
            <h3>${prod.Descripción}</h3>
            <p class="precio">${prod.Precio}</p>
            <p class="stock">Stock: ${prod.Stock}</p>
            <button>Agregar al carrito</button>
        `;

        contenedor.appendChild(card);
    });
}
