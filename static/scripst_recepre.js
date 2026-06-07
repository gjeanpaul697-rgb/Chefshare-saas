document.getElementById('form-premium').addEventListener('submit', function(event) {
    event.preventDefault(); 

    const referenciaInput = document.getElementById('referencia').value;
    const fechaActual = new Date().toLocaleString();
    const estado = "Obtencion de Premium";

    let contenidoCSV = "Fecha y Hora;Referencia;Estado del Plan\n";
    contenidoCSV += `${fechaActual};${referenciaInput};${estado}\n`;

    const blob = new Blob([contenidoCSV], { type: 'text/csv;charset=utf-8;' });

    const enlace = document.createElement("a");
    const url = URL.createObjectURL(blob);
    
    enlace.setAttribute("href", url);
    enlace.setAttribute("download", `registro_premium_${referenciaInput}.csv`);
    enlace.style.visibility = 'hidden';

    document.body.appendChild(enlace);
    enlace.click();
    document.body.removeChild(enlace);

    document.getElementById('mensaje-exito').classList.remove('oculto');

    document.getElementById('form-premium').reset();

    window.location.href = "/enlace/recetas_premium/"; 

});