const tg = window.Telegram?.WebApp || null;
if (tg) {
    tg.ready();
    tg.expand();
}

const QUEST_TASKS = [
    "Знайди стежку крізь туманний ліс і запали три старі ліхтарі на перехресті.",
    "Переправся через нічну річку, поки міст ще пам'ятає твоє ім'я.",
    "Розбуди вартового вежі одним словом, яке не можна вимовити двічі.",
    "Відшукай загублену карту в руїнах і познач на ній шлях до вогнища.",
    "Проведи мандрівника повз тихі камені, не озираючись на шепіт за спиною.",
];

const INVENTORY_POOL = [
    "ліхтар провідника",
    "карта без краю",
    "амулет тиші",
    "ключ від нічної брами",
    "фляга з теплою водою",
    "компас, що вказує на вогнище",
];

const MOOD_PHRASES = [
    "Сповнений енергії та готовий підкорювати гори!",
    "Задумливо дивлюся на зоряне небо...",
    "Трохи втомився біля багаття, але чекаю на похід.",
    "Вітер шепоче про нові пригоди — час вирушати в дорогу!",
];

const questButton = document.getElementById("quest-button");
const questText = document.getElementById("quest-text");
const inventoryButton = document.getElementById("inventory-button");
const inventoryList = document.getElementById("inventory-list");
const moodButton = document.getElementById("mood-button");
const moodText = document.getElementById("mood-text");
let currentTask = null;

if (tg) {
    tg.MainButton.onClick(() => {
        if (currentTask) {
            tg.sendData(JSON.stringify({ type: "quest", task: currentTask }));
        }
    });
}
let currentInventory = [];
let sendMode = null;

function handleMainButtonClick() {
  if (sendMode === "inventory") {
    const payload = {
      type: "inventory",
      items: currentInventory,
    };
    tg.sendData(JSON.stringify(payload));
    return;
  }
}

tg.MainButton.onClick(handleMainButtonClick);

function onCheckInventoryClick() {
  const items = pickRandomItems(INVENTORY_POOL, 3);
  currentInventory = items;

  renderInventory(currentInventory);

  sendMode = "inventory";
  tg.MainButton.setText("Надіслати спорядження в чат 🎒");
  tg.MainButton.show();
}

questButton.addEventListener("click", () => {
    const index = Math.floor(Math.random() * QUEST_TASKS.length);
    currentTask = QUEST_TASKS[index];
    questText.textContent = currentTask;
    if (tg) {
        tg.MainButton.setText("Надіслати завдання в чат 🚀");
        tg.MainButton.show();
    }
});

inventoryButton.addEventListener("click", () => {
    const pool = INVENTORY_POOL.slice();
    const picked = [];

    for (let i = 0; i < 3; i++) {
        const index = Math.floor(Math.random() * pool.length);
        picked.push(pool.splice(index, 1)[0]);
    }

    inventoryList.innerHTML = "";

    picked.forEach((item) => {
        const li = document.createElement("li");
        li.textContent = item;
        inventoryList.appendChild(li);
    });
});

moodButton.addEventListener("click", () => {
    const index = Math.floor(Math.random() * MOOD_PHRASES.length);
    moodText.textContent = MOOD_PHRASES[index];
});