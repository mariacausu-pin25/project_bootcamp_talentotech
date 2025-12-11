let index = 0;
const slider = document.querySelector('.slider');
const slides = document.querySelectorAll('.slider img');
const totalSlides = slides.length;

// Ajusta tamaño del slider al total de imágenes
slider.style.width = `${totalSlides * 100}%`;

function cambiarPromo() {
    index = (index + 1) % totalSlides;
    slider.style.transform = `translateX(-${index * 100}%)`;
}

setInterval(cambiarPromo, 4000); // 4 segundos para que se vea bien cada promo
