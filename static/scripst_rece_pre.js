
const botones = document.querySelectorAll('.rece_btn');

botones.forEach(boton => {
    boton.addEventListener('click', function() {
        const contenedor = this.closest('.receta-bloque');
        
        if (contenedor) {
            const infoReceta = contenedor.querySelector('.receta_info');
            
            if (infoReceta) {
                infoReceta.classList.toggle('show');
            }
        }
    });
});