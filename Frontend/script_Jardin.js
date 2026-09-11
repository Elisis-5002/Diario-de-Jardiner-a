const API_URL = "http://127.0.0.1:8000";

async function obtenerPlantas() {

    try {

        const res = await fetch(`${API_URL}/plantas`);

        if (!res.ok) {
            throw new Error("Error al obtener las plantas");
        }

        const plantas = await res.json();

        const contenedor =
            document.getElementById("contenedor-plantas");

        contenedor.innerHTML = "";

        plantas.forEach(planta => {

            contenedor.innerHTML += `
<div class="col-md-4 mb-4">

    <div class="card shadow">

        <div class="card-body">

            <h5 class="card-title">
                ${planta.planta_nombre}
            </h5>

            <p>
                Fecha:
                ${planta.planta_fecha}
            </p>

            <button
                class="btn btn-success"
                onclick="verDetalles(${planta.planta_id})">

                Ver detalles

            </button>

        </div>

    </div>

</div>
`;

        });

    }

    catch(error){

        console.error(error);
        alert("No fue posible conectar con el servidor.");

    }

}

function verDetalles(planta_id){

    window.location.href =
        `detPlanta.html?id=${planta_id}`;

}

obtenerPlantas();