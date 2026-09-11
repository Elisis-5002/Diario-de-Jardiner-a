const API_URL = "http://127.0.0.1:8000";

let especieSeleccionada = null;


//Busca la especie
async function buscarEspecie() {

    const nombre = document.getElementById("txtBusqueda").value.trim();

    if (nombre === "") {
        alert("Escriba el nombre de una planta.");
        return;
    }

    try {

        const respuesta = await fetch(
            `${API_URL}/buscar_especie?nombre=${encodeURIComponent(nombre)}`
        );

        if (!respuesta.ok) {
            throw new Error("Error al buscar especies.");
        }

        const especies = await respuesta.json();

        mostrarResultados(especies);

    } catch (error) {

        console.error(error);
        alert("No fue posible buscar la especie.");

    }

}


//Muestra resultados
function mostrarResultados(especies) {

    const contenedor =
        document.getElementById("contenedorResultados");

    contenedor.innerHTML = "";

    if (especies.length === 0) {

        contenedor.innerHTML = `
            <div class="col-12">
                <div class="alert alert-warning">
                    No se encontraron especies.
                </div>
            </div>
        `;

        return;
    }

    especies.forEach(especie => {

        contenedor.innerHTML += `

<div class="col-md-4 mb-4">

    <div class="card shadow h-100">

        <img
            src="${especie.imagen || 'imagenes/no-image.png'}"
            class="card-img-top"
            style="height:220px; object-fit:cover;">

        <div class="card-body">

            <h5>
                ${especie.nombre_comun ?? "Sin nombre común"}
            </h5>

            <p>
                <i>
                    ${especie.nombre_cientifico}
                </i>
            </p>

            <button
                class="btn btn-success w-100"
                onclick='seleccionarEspecie(${JSON.stringify(especie)})'>

                Seleccionar

            </button>

        </div>

    </div>

</div>

`;

    });

}

//Seleccionar especie
function seleccionarEspecie(especie) {

    especieSeleccionada = especie;

    document.getElementById("especieSeleccionada").style.display = "block";

    document.getElementById("imagenSeleccionada").src =
        especie.imagen || "imagenes/no-image.png";

    document.getElementById("nombreComun").innerHTML =
        especie.nombre_comun ?? "Sin nombre común";

    document.getElementById("nombreCientifico").innerHTML =
        especie.nombre_cientifico;

}

//Guardar
const formulario = document.getElementById("form-planta");

formulario.addEventListener("submit", async function (event) {

    event.preventDefault();

    if (!especieSeleccionada) {

        alert("Primero seleccione una especie.");

        return;
    }

    const planta = {

        planta_nombre: document.getElementById("planta_nombre").value,

        usr_id:1, // Mientras no integremos los login, para facilitar las pruebas

        api_ref_id: especieSeleccionada.api_ref_id

    };

    try {

        const respuesta = await fetch(`${API_URL}/plantas`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(planta)

        });

        if (!respuesta.ok) {

            const error = await respuesta.text();

            console.error(error);

            throw new Error("No se pudo registrar la planta.");

        }

        alert("Planta registrada correctamente.");

        window.location.href = "jardin.html";

    } catch (error) {

        console.error(error);

        alert("Ocurrió un error al registrar la planta.");

    }

});