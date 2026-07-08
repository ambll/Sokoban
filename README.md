# Sokoban

[Русский](#русский) • [English](#english)

---

# Русский

**Sokoban** — это классическая головоломка, разработанная на **Python** с использованием библиотеки **Pygame**.

Проект был создан в качестве учебной работы во время обучения в колледже. Несмотря на простую структуру проекта, в игре реализованы полноценные игровые механики, собственная пиксельная графика, анимации, меню и система уровней.

## Возможности

- 15 игровых уровней;
- главное меню;
- меню выбора уровней;
- меню настроек;
- фоновая музыка и звуковые эффекты;
- анимации движения персонажа;
- победная анимация после прохождения уровня;
- карты, созданные в **Tiled**;
- собственная пиксельная графика, нарисованная в **Aseprite**.

## Скриншоты

### Главное меню

![Main menu](assets/screenshots/menu.png)

### Игровой процесс

![Gameplay](assets/screenshots/gameplay.png)

## Используемые технологии

- Python 3.12
- Pygame
- PyTMX
- Tiled Map Editor
- Aseprite

## Запуск

Клонируйте репозиторий:

```bash
git clone https://github.com/ambll/Sokoban.git
cd Sokoban
```

Создайте виртуальное окружение:

```bash
python -m venv .venv
```

Активируйте его.

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

Установите зависимости:

```bash
pip install -r requirements.txt
```

Запустите игру:

```bash
python main.py
```

> **Примечание**
>
> Проект разрабатывался на Python **3.12**. На более новых версиях Python (например, 3.14) некоторые сборки Pygame могут не поддерживать загрузку PNG-изображений, поэтому рекомендуется использовать Python 3.12.

## Структура проекта

```text
Sokoban/
├── character_box/      # Спрайты игрока и ящиков
├── font/               # Шрифты
├── maps/               # Карты уровней (.tmx)
├── sound/              # Музыка и звуки
├── sprites/            # Интерфейс и игровые изображения
├── classes.py          # Основная логика игры
├── main.py             # Точка входа
├── sprite_shitt.tsx    # Tileset для Tiled
├── sprite_shitt_.png   # Атлас тайлов
└── README.md
```

---

# English

**Sokoban** is a classic puzzle game written in **Python** using the **Pygame** library.

The project was created as a college assignment. Although the project structure is quite simple, it features complete gameplay mechanics, custom pixel art, animations, menus, and multiple handcrafted levels.

## Features

- 15 playable levels;
- main menu;
- level selection menu;
- settings menu;
- background music and sound effects;
- player walking animations;
- victory animation after completing a level;
- levels created with **Tiled**;
- custom pixel art drawn in **Aseprite**.

## Screenshots

### Main Menu

![Main menu](assets/screenshots/menu.png)

### Gameplay

![Gameplay](assets/screenshots/gameplay.png)

## Technologies

- Python 3.12
- Pygame
- PyTMX
- Tiled Map Editor
- Aseprite

## Running

Clone the repository:

```bash
git clone https://github.com/ambll/Sokoban.git
cd Sokoban
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it.

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the game:

```bash
python main.py
```

> **Note**
>
> The project was originally developed with **Python 3.12**. Some newer Python versions (such as 3.14) may use Pygame builds without PNG image support, so Python 3.12 is recommended.

## Project Structure

```text
Sokoban/
├── character_box/
├── font/
├── maps/
├── sound/
├── sprites/
├── classes.py
├── main.py
├── sprite_shitt.tsx
├── sprite_shitt_.png
└── README.md
```