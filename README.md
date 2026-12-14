# FLscriptforAKAI
script for FL Studio to make AKAI APC key 25 MKII MK2 work with
# AKAI APC Key 25 MK2
## FL Studio 21 — Custom MIDI Script Manual

---

# 🇷🇺 РУССКАЯ ВЕРСИЯ

## 1. Обзор

Этот скрипт превращает AKAI APC Key 25 MK2 в дополнительный контроллер для FL Studio 21.

Он позволяет управлять Playlist, выбирать паттерны и каналы Channel Rack, работать с Mixer, регулировать параметры эффектов и управлять воспроизведением — практически не используя мышь.

Контроллер разделён на несколько функциональных зон:

- **Pad Grid** — выбор дорожек, паттернов и каналов.
- **Knob Modes** — переключение режимов восьми ручек.
- **Navigation Buttons** — навигация по Playlist и Mixer.
- **Transport Controls** — управление воспроизведением и записью.

## 2. Pad Grid — основная сетка пэдов

В обычном режиме сетка из 40 пэдов разделена на три функциональные зоны.

| Зона | Назначение |
|---|---|
| Первый столбец | Mute Playlist-дорожек |
| Средние шесть столбцов | Выбор паттернов |
| Последний столбец | Выбор Playlist-дорожек |

### Mute — первый столбец

Нажатие на пэд отключает или включает соответствующую Playlist-дорожку.

Пять пэдов соответствуют пяти дорожкам текущей страницы.

- Красный — дорожка выключена.
- Розовый — дорожка включена.

**Важно:** Mute управляет состоянием Playlist-дорожки. Уже звучащий звук может не остановиться мгновенно и иногда продолжает воспроизводиться до следующего цикла.

### Pattern Selection — средние шесть столбцов

Позволяет выбирать паттерны прямо с контроллера.

Сетка предоставляет доступ к 30 паттернам:

- Первый ряд — Pattern 1–6.
- Второй ряд — Pattern 7–12.
- Третий ряд — Pattern 13–18.
- Четвёртый ряд — Pattern 19–24.
- Пятый ряд — Pattern 25–30.

Белый цвет обозначает текущий паттерн, фиолетовый — остальные.

### Track Selection — последний столбец

Нажатие на пэд выбирает соответствующую Playlist-дорожку.

Зелёный цвет обозначает выбранную дорожку, розовый — остальные.

## 3. Channel Rack Mode

Нажмите **REC ARM**, чтобы открыть Channel Rack и переключить пэды в режим выбора каналов.

В этом режиме все 40 пэдов используются для выбора каналов Channel Rack.

| Ряд пэдов | Каналы |
|---|---|
| Первый | 1–8 |
| Второй | 9–16 |
| Третий | 17–24 |
| Четвёртый | 25–32 |
| Пятый | 33–40 |

- Белый — выбранный канал.
- Фиолетовый — остальные каналы.

Повторное нажатие **REC ARM** закрывает Channel Rack и возвращает обычный режим Playlist.

**Рекомендация:** перед использованием выберите группу **All** в самом Channel Rack. Скрипт использует текущую группу, но не переключает фильтр групп автоматически.

## 4. Mixer Control

### Открытие Mixer

Нажмите **SHIFT**, чтобы открыть Mixer.

Повторное нажатие SHIFT закрывает окно.

### Mixer Navigation

Кнопки LEFT и RIGHT переключают банки Mixer.

Каждый банк содержит восемь дорожек.

Например:

- Первый банк — Mixer Tracks 1–8.
- Второй банк — Mixer Tracks 9–16.
- Третий банк — Mixer Tracks 17–24.

Кнопки UP и DOWN для Mixer не используются — они переключают страницы Playlist.

### Восемь ручек

Ручки работают с дорожками текущего Mixer-банка. Их назначение зависит от выбранного режима.

## 5. Knob Modes — режимы ручек

Четыре кнопки над сеткой переключают режимы восьми ручек.

### VOLUME

Управление громкостью восьми дорожек текущего Mixer-банка.

Поворот ручки вправо увеличивает громкость, влево — уменьшает.

### PAN

Управление панорамой восьми дорожек.

Поворот вправо смещает звук вправо, влево — влево.

### SEND

Управление уровнем Mix эффекта в слотах выбранной Mixer-дорожки.

Каждая ручка соответствует отдельному слоту:

- Knob 1 — Slot 1.
- Knob 2 — Slot 2.
- ...
- Knob 8 — Slot 8.

Для работы режима на выбранной дорожке должны быть соответствующие эффекты. Доступность зависит от поддерживаемых функций Mixer API в установленной версии FL Studio.

### DEVICE

Управление отправкой сигнала с выбранной Mixer-дорожки на восемь заранее заданных Bus-дорожек.

Каждая ручка соответствует отдельному Bus:

- Knob 1 — Bus 10.
- Knob 2 — Bus 11.
- ...
- Knob 8 — Bus 17.

Нумерация здесь указана с учётом того, что в скрипте используются внутренние индексы Mixer от 0 до 16.

Для работы режима необходимы доступные функции Mixer Routing API.

## 6. Navigation Buttons

| Кнопка | Функция |
|---|---|
| UP | Предыдущая страница Playlist |
| DOWN | Следующая страница Playlist |
| LEFT | Предыдущий банк Mixer |
| RIGHT | Следующий банк Mixer |
| SHIFT | Открыть / закрыть Mixer |
| REC ARM | Открыть / закрыть Channel Rack |

### Playlist Pages

Playlist разделён на страницы по пять дорожек.

Кнопки UP и DOWN позволяют перемещаться между страницами.

Например:
- Page 1 — Tracks 1–5.
- Page 2 — Tracks 6–10.
- Page 3 — Tracks 11–15.

После переключения страницы пэды автоматически обновляют подсветку.

## 7. Solo and Mute Buttons

### SOLO

Переключает Solo для выбранной Playlist-дорожки.

Перед использованием выберите нужную дорожку последним столбцом пэдов.

### MUTE

Переключает Mute для выбранной Playlist-дорожки.

Также можно использовать первый столбец пэдов, чтобы управлять Mute каждой из пяти дорожек текущей страницы.

## 8. Transport Controls

| Кнопка | Функция |
|---|---|
| PLAY | Запуск / управление воспроизведением |
| RECORD | Включение записи |
| STOP ALL | Остановка и возврат в начало песни |
| CLIP STOP | Создание нового паттерна |
| SELECT | Выбор первой Playlist-дорожки текущей страницы |

### CLIP STOP — New Pattern

Нажатие CLIP STOP создаёт новый паттерн в первом доступном пустом слоте и переключает FL Studio на него.

Это удобно, когда нужно быстро начать новую музыкальную часть.

### STOP ALL

Останавливает воспроизведение и возвращает позицию песни в начало.

---

## 9. Подсветка

Подсветка пэдов помогает ориентироваться в текущем состоянии проекта.

| Цвет | Значение |
|---|---|
| Красный | Playlist-дорожка заглушена |
| Розовый | Обычная Playlist-дорожка |
| Зелёный | Выбранная Playlist-дорожка |
| Фиолетовый | Неактивный паттерн или канал |
| Белый | Выбранный паттерн или канал |
| Выключенный | Недоступный элемент |

Некоторые цвета могут отображаться немного иначе в зависимости от настроек подсветки APC.

## 10. Рекомендуемый порядок работы

1. Откройте проект FL Studio.
2. Убедитесь, что APC Key 25 MK2 подключён и MIDI Script активен.
3. Используйте средние пэды для выбора паттернов.
4. Используйте первый столбец для Mute, последний — для выбора дорожек.
5. Нажмите REC ARM, чтобы перейти к Channel Rack.
6. Нажмите SHIFT, чтобы открыть Mixer.
7. Выберите нужный режим ручек и управляйте параметрами.
8. Используйте транспортные кнопки для воспроизведения, записи и создания новых паттернов.

---

# 🇬🇧 ENGLISH VERSION

## 1. Overview

This custom script turns the AKAI APC Key 25 MK2 into an additional controller for FL Studio 21.

It allows you to control the Playlist, select patterns and Channel Rack channels, work with the Mixer, adjust effect parameters, and control playback — with minimal mouse interaction.

The controller is divided into several functional sections:

- **Pad Grid** — track, pattern, and channel selection.
- **Knob Modes** — switching between the eight encoder modes.
- **Navigation Buttons** — Playlist and Mixer navigation.
- **Transport Controls** — playback and recording.

## 2. Pad Grid

In normal mode, the 40-pad grid is divided into three functional areas.

| Area | Function |
|---|---|
| First column | Playlist track Mute |
| Middle six columns | Pattern selection |
| Last column | Playlist track selection |

### Mute — First Column

Pressing a pad toggles the corresponding Playlist track's mute state.

The five pads control five tracks on the current Playlist page.

- Red — track is muted.
- Pink — track is active.

**Note:** Mute controls the Playlist track state. Audio that is already playing may not stop immediately and can sometimes continue until the next playback cycle.

### Pattern Selection — Middle Six Columns

Select patterns directly from the controller.

The grid provides access to 30 patterns:

- Row 1 — Patterns 1–6.
- Row 2 — Patterns 7–12.
- Row 3 — Patterns 13–18.
- Row 4 — Patterns 19–24.
- Row 5 — Patterns 25–30.

White indicates the current pattern. Purple indicates the other patterns.

### Track Selection — Last Column

Press a pad to select the corresponding Playlist track.

Green indicates the selected track. Pink indicates the other tracks.

## 3. Channel Rack Mode

Press **REC ARM** to open the Channel Rack and switch the pads to channel selection mode.

In this mode, all 40 pads are used to select Channel Rack channels.

| Pad Row | Channels |
|---|---|
| First | 1–8 |
| Second | 9–16 |
| Third | 17–24 |
| Fourth | 25–32 |
| Fifth | 33–40 |

- White — selected channel.
- Purple — other channels.

Press **REC ARM** again to close the Channel Rack and return to normal Playlist mode.

**Recommendation:** Select the **All** group in the Channel Rack before using this mode. The script uses the currently selected group but does not automatically change the group filter.

## 4. Mixer Control

### Opening the Mixer

Press **SHIFT** to open the Mixer.

Press SHIFT again to close it.

### Mixer Navigation

LEFT and RIGHT switch between Mixer banks.

Each bank contains eight tracks.

For example:

- Bank 1 — Mixer Tracks 1–8.
- Bank 2 — Mixer Tracks 9–16.
- Bank 3 — Mixer Tracks 17–24.

UP and DOWN are used for Playlist navigation, not Mixer navigation.

### Eight Encoders

The eight encoders control tracks in the current Mixer bank. Their function depends on the selected mode.

## 5. Knob Modes

The four buttons above the pad grid switch the eight encoders between different modes.

### VOLUME

Controls the volume of the eight tracks in the current Mixer bank.

Turn right to increase volume and left to decrease it.

### PAN

Controls the stereo panning of the eight tracks.

Turn right to move the sound to the right, and left to move it to the left.

### SEND

Controls the effect Mix level in the selected Mixer track's effect slots.

Each encoder corresponds to a separate slot:

- Knob 1 — Slot 1.
- Knob 2 — Slot 2.
- ...
- Knob 8 — Slot 8.

The selected track must contain the corresponding effects. Availability depends on the Mixer API functions supported by your FL Studio version.

### DEVICE

Controls signal routing from the selected Mixer track to eight predefined Bus tracks.

Each encoder corresponds to a separate Bus:

- Knob 1 — Bus 10.
- Knob 2 — Bus 11.
- ...
- Knob 8 — Bus 17.

These names use Mixer track numbering starting at 1; the script itself uses internal Mixer indices starting at 0.

This mode requires the necessary Mixer Routing API functions.

## 6. Navigation Buttons

| Button | Function |
|---|---|
| UP | Previous Playlist page |
| DOWN | Next Playlist page |
| LEFT | Previous Mixer bank |
| RIGHT | Next Mixer bank |
| SHIFT | Open / close Mixer |
| REC ARM | Open / close Channel Rack |

### Playlist Pages

The Playlist is divided into pages of five tracks.

Use UP and DOWN to navigate between pages.

For example:
- Page 1 — Tracks 1–5.
- Page 2 — Tracks 6–10.
- Page 3 — Tracks 11–15.

The pad LEDs update automatically when switching pages.

## 7. Solo and Mute Buttons

### SOLO

Toggles Solo for the currently selected Playlist track.

Select the desired track using the last column of the pad grid.

### MUTE

Toggles Mute for the currently selected Playlist track.

You can also use the first pad column to control the Mute state of each of the five tracks on the current page.

## 8. Transport Controls

| Button | Function |
|---|---|
| PLAY | Start / control playback |
| RECORD | Enable recording |
| STOP ALL | Stop playback and return to the beginning |
| CLIP STOP | Create a new pattern |
| SELECT | Select the first Playlist track on the current page |

### CLIP STOP — New Pattern

Pressing CLIP STOP creates a new pattern in the first available empty slot and switches FL Studio to it.

Useful for quickly starting a new musical section.

### STOP ALL

Stops playback and moves the song position back to the beginning.

---

## 9. LED Feedback

Pad colors help you understand the current project state.

| Color | Meaning |
|---|---|
| Red | Playlist track is muted |
| Pink | Normal Playlist track |
| Green | Selected Playlist track |
| Purple | Inactive pattern or channel |
| White | Selected pattern or channel |
| Off | Unavailable element |

Some colors may look slightly different depending on APC LED settings.

## 10. Recommended Workflow

1. Open your FL Studio project.
2. Make sure the APC Key 25 MK2 is connected and the MIDI script is active.
3. Use the middle pads to select patterns.
4. Use the first column for Mute and the last column for track selection.
5. Press REC ARM to switch to the Channel Rack.
6. Press SHIFT to open the Mixer.
7. Select a knob mode and adjust the desired parameters.
8. Use the transport buttons for playback, recording, and creating new patterns.

---

**AKAI APC Key 25 MK2 — Custom FL Studio 21 Controller Script**  
*Designed for a faster and more hands-on music production workflow.*
