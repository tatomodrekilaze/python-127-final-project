const languageButton = document.querySelector("[data-language]");
const toast = document.getElementById("lang-toast");
let timer;

languageButton.addEventListener("click", function () {
    toast.hidden = false;
    clearTimeout(timer);
    timer = setTimeout(function () {
        toast.hidden = true;
    }, 6000);
});

const arrows = document.querySelectorAll("[data-scroll]");

for (const arrow of arrows) {
    arrow.addEventListener("click", function () {
        const row = arrow.closest(".shelf").querySelector(".film-row");
        const distance = row.clientWidth * 0.8 * Number(arrow.dataset.scroll);
        row.scrollBy({ left: distance, behavior: "smooth" });
    });
}

for (const video of document.querySelectorAll(".comment-sticker video")) {
    video.muted = true;
    video.play().catch(function () {
        // Allow manual playback if the browser blocks autoplay.
        video.controls = true;
    });
}
