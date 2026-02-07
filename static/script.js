const form = document.getElementById("uploadForm");
const imageInput = document.getElementById("imageInput");
const uploadText = document.getElementById("uploadText");
const fileNameText = document.getElementById("fileName");

const paletteDiv = document.getElementById("colorPalette");
const summaryText = document.getElementById("summaryText");
const shoppingLinksDiv = document.getElementById("shoppingLinks");

/* Upload confirmation */
imageInput.addEventListener("change", () => {
    uploadText.textContent = "✅ Photo uploaded";
    fileNameText.textContent = imageInput.files[0].name;
});

/* Submit */
form.addEventListener("submit", async (e) => {
    e.preventDefault();

    paletteDiv.innerHTML = "";
    summaryText.textContent = "✨ Analyzing your style profile...";
    shoppingLinksDiv.innerHTML = "";

    const response = await fetch("/analyze", {
        method: "POST",
        body: new FormData(form)
    });

    const data = await response.json();

    // Color palette mapping by skin tone
    const toneColors = {
        Fair: ["#EADBC8", "#C1A3A3", "#8C6A5D"],
        Medium: ["#C68642", "#8D6E63", "#2F4F4F"],
        Olive: ["#6B8E23", "#556B2F", "#A0522D"],
        Deep: ["#4B2E2B", "#1C1C1C", "#8B4513"]
    };

    toneColors[data.skin_tone]?.forEach(color => {
        const chip = document.createElement("div");
        chip.className = "color-chip";
        chip.style.background = color;
        paletteDiv.appendChild(chip);
    });

    summaryText.textContent = data.advice;

    // Shopping links
    const shoppingSites = {
        Myntra: "https://www.myntra.com",
        Amazon: "https://www.amazon.in",
        Ajio: "https://www.ajio.com",
        Zara: "https://www.zara.com/in"
    };

    Object.entries(shoppingSites).forEach(([name, url]) => {
        const link = document.createElement("a");
        link.href = url;
        link.target = "_blank";
        link.className = "shop-link";
        link.textContent = name;
        shoppingLinksDiv.appendChild(link);
    });
});
