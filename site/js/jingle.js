const button = document.getElementById("jingle-play");
const audio = document.getElementById("jingle-audio");

if (button && audio) {
  audio.removeAttribute("controls");
  button.hidden = false;
  const label = button.textContent;

  button.addEventListener("click", () => {
    audio.currentTime = 0;
    audio.play();
  });
  audio.addEventListener("play", () => (button.textContent = "Jingle wird abgespielt …"));
  audio.addEventListener("ended", () => (button.textContent = label));
}
