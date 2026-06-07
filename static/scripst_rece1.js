document.addEventListener('DOMContentLoaded', function() {
    const botones = document.querySelectorAll('.rece_btn');

    botones.forEach(boton => {
        boton.addEventListener('click', function() {
            const contenedorPadre = this.closest('.receta-contenedor');
            const info = contenedorPadre.querySelector('.receta_info');
            
            if (info) {
                info.classList.toggle('show');
                console.log("Clic detectado y clase 'show' alternada.");
            } else {
                console.error("No se encontró el elemento .receta_info");
            }
        });
    });
});
