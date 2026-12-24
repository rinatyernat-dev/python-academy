import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js";

const stage = document.getElementById("game-stage");
const scoreNode = document.getElementById("game-score");
const messageNode = document.getElementById("game-message");
const resetButton = document.getElementById("reset-game");

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x0a1224);
scene.fog = new THREE.Fog(0x0a1224, 12, 35);
const camera = new THREE.PerspectiveCamera(55, stage.clientWidth / stage.clientHeight, 0.1, 100);
camera.position.set(0, 9, 12);
camera.lookAt(0, 0, 0);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.setSize(stage.clientWidth, stage.clientHeight);
renderer.shadowMap.enabled = true;
stage.appendChild(renderer.domElement);

scene.add(new THREE.HemisphereLight(0xb9d7ff, 0x25334c, 2));
const sun = new THREE.DirectionalLight(0xffffff, 2.2);
sun.position.set(5, 10, 6);
sun.castShadow = true;
scene.add(sun);

const floor = new THREE.Mesh(new THREE.PlaneGeometry(22, 22), new THREE.MeshStandardMaterial({ color: 0x172544, roughness: 0.85 }));
floor.rotation.x = -Math.PI / 2;
floor.receiveShadow = true;
scene.add(floor);
const grid = new THREE.GridHelper(22, 22, 0x526b9a, 0x26395e);
grid.position.y = 0.015;
scene.add(grid);

const player = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.9, 0.9), new THREE.MeshStandardMaterial({ color: 0x53b9ff, metalness: 0.25, roughness: 0.3 }));
player.position.set(-4, 0.55, 0);
player.castShadow = true;
scene.add(player);

const coin = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.14, 12, 24), new THREE.MeshStandardMaterial({ color: 0xffd45c, emissive: 0x7a4c00, metalness: 0.65, roughness: 0.25 }));
coin.position.set(4, 0.8, 2);
coin.rotation.x = Math.PI / 2;
scene.add(coin);

const keys = new Set();
let score = 0;
const limit = 9.4;
window.addEventListener("keydown", (event) => { const key = event.key.toLowerCase(); if (["arrowup", "arrowdown", "arrowleft", "arrowright", "w", "a", "s", "d"].includes(key)) { event.preventDefault(); keys.add(key); } });
window.addEventListener("keyup", (event) => keys.delete(event.key.toLowerCase()));
function placeCoin() {
  coin.position.set((Math.random() * 14) - 7, 0.8, (Math.random() * 14) - 7);
}
function resetGame() {
  score = 0;
  scoreNode.textContent = "0";
  player.position.set(-4, 0.55, 0);
  placeCoin();
  messageNode.textContent = "Алтын шарға жет!";
}
resetButton.addEventListener("click", resetGame);

function animate() {
  requestAnimationFrame(animate);
  const speed = 0.11;
  if (keys.has("arrowup") || keys.has("w")) player.position.z -= speed;
  if (keys.has("arrowdown") || keys.has("s")) player.position.z += speed;
  if (keys.has("arrowleft") || keys.has("a")) player.position.x -= speed;
  if (keys.has("arrowright") || keys.has("d")) player.position.x += speed;
  player.position.x = THREE.MathUtils.clamp(player.position.x, -limit, limit);
  player.position.z = THREE.MathUtils.clamp(player.position.z, -limit, limit);
  coin.rotation.z += 0.035;
  coin.position.y = 0.8 + Math.sin(Date.now() * 0.003) * 0.12;
  if (player.position.distanceTo(coin.position) < 0.9) {
    score += 1;
    scoreNode.textContent = String(score);
    messageNode.textContent = score >= 5 ? "Тамаша! Сен 5 қазына жинадың!" : "Жарайсың! Келесі қазынаны ізде.";
    placeCoin();
  }
  camera.position.x += (player.position.x * 0.18 - camera.position.x) * 0.025;
  camera.position.z += ((player.position.z + 12) - camera.position.z) * 0.025;
  camera.lookAt(player.position.x, 0, player.position.z);
  renderer.render(scene, camera);
}

window.addEventListener("resize", () => {
  const width = stage.clientWidth;
  const height = stage.clientHeight;
  camera.aspect = width / height;
  camera.updateProjectionMatrix();
  renderer.setSize(width, height);
});
animate();
