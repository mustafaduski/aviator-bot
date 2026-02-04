const plane = document.getElementById('plane');
const multiText = document.getElementById('multiplier');
const betBtn = document.getElementById('betBtn');
const cashBtn = document.getElementById('cashBtn');

let multi = 1.0;
let isFlying = false;

function startFlight() {
    multi = 1.0;
    isFlying = true;
    let posX = 20;
    let posY = 20;
    
    betBtn.classList.add('hidden');
    cashBtn.classList.remove('hidden');
    multiText.style.color = "white";

    const crashPoint = (Math.random() * 5 + 1.2).toFixed(2);

    const interval = setInterval(() => {
        if (!isFlying) {
            clearInterval(interval);
            return;
        }

        multi += 0.02;
        posX += 2.5;
        posY += 1.2;

        multiText.innerText = multi.toFixed(2) + "x";
        plane.style.left = posX + "px";
        plane.style.bottom = posY + "px";

        if (multi >= crashPoint) {
            isFlying = false;
            clearInterval(interval);
            multiText.innerText = "💥 CRASHED!";
            multiText.style.color = "#ff4d4d";
            setTimeout(resetGame, 3000);
        }
    }, 60);
}

function resetGame() {
    isFlying = false;
    plane.style.left = "20px";
    plane.style.bottom = "20px";
    betBtn.classList.remove('hidden');
    cashBtn.classList.add('hidden');
    multiText.innerText = "1.00x";
    multiText.style.color = "white";
}

betBtn.addEventListener('click', startFlight);
cashBtn.addEventListener('click', () => {
    if(isFlying) {
        isFlying = false;
        alert("Piroz e! Te bir: " + multi.toFixed(2) + "x");
        resetGame();
    }
});