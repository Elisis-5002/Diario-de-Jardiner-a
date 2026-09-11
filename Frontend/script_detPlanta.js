//leer el id de la planta, solicitar al fastAPI los datos y llenarlos en automático en el html
const API_URL = "http://127.0.0.1:8000";

// Obtener el id enviado desde jardin.html
const parametros = new URLSearchParams(window.location.search);

const planta_id = parametros.get("id");

// Consultar la API
async function obtenerPlanta() {

    try {

        const respuesta = await fetch(
            `${API_URL}/plantas/${planta_id}`
        );

        if (!respuesta.ok) {
            throw new Error("No fue posible obtener la planta.");
        }

        const planta = await respuesta.json();

        // Mostrar información

        document.getElementById("nombre-planta").textContent =
            planta.planta_nombre;

        document.getElementById("fecha").textContent =
            planta.planta_fecha;

    }
    catch(error){

        console.error(error);

        alert("Error al cargar la información de la planta.");

    }

}

obtenerPlanta();