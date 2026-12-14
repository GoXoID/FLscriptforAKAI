# AKAI APC Key 25 MK2 — FL Studio 21 Custom MIDI Script

**Custom MIDI controller script for FL Studio 21**  
**Пользовательский MIDI-скрипт для FL Studio 21**

---
***Я решил навайбкодить скрипт для FL studio 21. Распространяется также на любые версии выше.***
***Если у вас есть ко мне вопросы и предложения - рад их выслушать. Свяжитесь со мной в Telegram @goxoid***

# ru Русский

## О проекте

Этот скрипт позволяет использовать **AKAI APC Key 25 MK2** в качестве полноценного контроллера для FL Studio 21.

Он добавляет управление Playlist, Mixer, Channel Rack, паттернами, транспортом и параметрами Mixer через энкодеры.

## Возможности

- Управление громкостью и панорамой Mixer.
- Переключение между банками Mixer.
- Управление Send и Device-режимами энкодеров.
- Выбор паттернов с помощью пэдов.
- Переключение и заглушение Playlist-дорожек.
- Выбор каналов в Channel Rack.
- Управление воспроизведением и записью.
- Создание новых паттернов.
- Световая индикация режимов и состояний.

## Установка

1. Подключите AKAI APC Key 25 MK2 к компьютеру.
2. Откройте папку пользовательских MIDI-скриптов FL Studio:

   ```text
   Documents/Image-Line/FL Studio/Settings/Hardware/
   ```

3. Создайте папку `ЛЮБОЕ НАЗВАНИЕ`.
4. Поместите файл скрипта `device_APC_Key25_MK2_FL21_RESTORE.py` в эту папку.
5. Перезапустите FL Studio.
6. Откройте **Options → MIDI Settings** (F10).

### Настройка MIDI

**Input:**
- Device: `MIDIIN2 (APC Key 25 mk2)`
- Enable: On
- Controller Type: `AKAI APC Key 25 MK2 - FL Studio 21 Custom`
- Port: `1`

**Output:**
- Device: `MIDIOUT2 (APC Key 25 mk2)`
- Port: `1`

Входной и выходной порты должны совпадать.

## Управление

### Пэды

| Область | Функция |
|---|---|
| Первый столбец | Mute Playlist-дорожек |
| Центральные шесть столбцов | Выбор паттернов 1–30 |
| Последний столбец | Выбор Playlist-дорожек |

### Режим Channel Rack

Нажмите **REC ARM**, чтобы открыть или закрыть Channel Rack и переключить режим выбора каналов.

В этом режиме пэды выбирают каналы Channel Rack.

Для отображения всех каналов выберите группу **All** в самом Channel Rack.

### Mixer

Нажмите **SHIFT**, чтобы открыть или закрыть Mixer.

Кнопки **LEFT / RIGHT** переключают банки Mixer. Каждый банк содержит восемь дорожек.

### Режимы энкодеров

| Кнопка | Режим | Назначение |
|---|---|---|
| VOLUME | Volume | Громкость Mixer-дорожек |
| PAN | Pan | Панорама Mixer-дорожек |
| SEND | Send | Уровень эффекта в соответствующем слоте |
| DEVICE | Device | Управление отправкой сигнала на BUS-дорожки |

В Device-режиме используются BUS-дорожки Mixer 10–17.

### Навигация

| Кнопка | Функция |
|---|---|
| UP | Предыдущая страница Playlist |
| DOWN | Следующая страница Playlist |
| LEFT | Предыдущий банк Mixer |
| RIGHT | Следующий банк Mixer |

### Playlist

| Кнопка | Функция |
|---|---|
| MUTE | Заглушить выбранную Playlist-дорожку |
| SOLO | Включить или выключить Solo выбранной Playlist-дорожки |
| SELECT | Выбрать первую Playlist-дорожку текущей страницы |

### Транспорт и паттерны

| Кнопка | Функция |
|---|---|
| PLAY | Запуск / остановка воспроизведения |
| RECORD | Включение / выключение записи |
| STOP ALL | Остановка и возврат воспроизведения в начало |
| CLIP STOP | Создание нового пустого паттерна |

## Световая индикация

Пэды используют разные цвета для отображения состояния:

- **Purple** — обычный доступный паттерн или канал.
- **White** — выбранный паттерн или канал.
- **Red** — заглушённая Playlist-дорожка.
- **Pink** — активная Playlist-дорожка.
- **Green** — выбранная Playlist-дорожка.

## Примечания

- Скрипт предназначен для FL Studio 21.
- Некоторые функции зависят от доступности соответствующих методов в MIDI API FL Studio.
- Для выбора всех каналов Channel Rack необходимо вручную установить группу All.
- Mute Playlist-дорожек использует стандартный механизм FL Studio. Моментальное прекращение уже звучащего аудио может зависеть от содержимого дорожки и маршрутизации.

---

# en English

## About

This script allows you to use the **AKAI APC Key 25 MK2** as a custom controller for FL Studio 21.

It provides control over the Playlist, Mixer, Channel Rack, patterns, transport functions and Mixer parameters using the controller's encoders.

## Features

- Mixer volume and pan control.
- Mixer bank navigation.
- Send and Device encoder modes.
- Pattern selection using pads.
- Playlist track selection and muting.
- Channel Rack channel selection.
- Playback and recording controls.
- New pattern creation.
- LED feedback for modes and states.

## Installation

1. Connect the AKAI APC Key 25 MK2 to your computer.
2. Open the FL Studio user MIDI scripts folder:

   ```text
   Documents/Image-Line/FL Studio/Settings/Hardware/
   ```

3. Create a folder named `ANY NAME`.
4. Place `device_APC_Key25_MK2_FL21_RESTORE.py` inside it.
5. Restart FL Studio.
6. Open **Options → MIDI Settings** (F10).

### MIDI Configuration

**Input:**
- Device: `MIDIIN2 (APC Key 25 mk2)`
- Enable: On
- Controller Type: `AKAI APC Key 25 MK2 - FL Studio 21 Custom`
- Port: `1`

**Output:**
- Device: `MIDIOUT2 (APC Key 25 mk2)`
- Port: `1`

The input and output ports must match.

## Controls

### Pads

| Area | Function |
|---|---|
| First column | Playlist track mute |
| Middle six columns | Pattern selection, 1–30 |
| Last column | Playlist track selection |

### Channel Rack Mode

Press **REC ARM** to open or close the Channel Rack and switch channel selection mode.

In this mode, the pads select Channel Rack channels.

To display all channels, manually select the **All** group in the Channel Rack.

### Mixer

Press **SHIFT** to open or close the Mixer.

Use **LEFT / RIGHT** to navigate between Mixer banks. Each bank contains eight tracks.

### Encoder Modes

| Button | Mode | Function |
|---|---|---|
| VOLUME | Volume | Mixer track volume |
| PAN | Pan | Mixer track panning |
| SEND | Send | Effect slot mix level |
| DEVICE | Device | Routing to BUS tracks |

Device mode uses Mixer BUS tracks 10–17.

### Navigation

| Button | Function |
|---|---|
| UP | Previous Playlist page |
| DOWN | Next Playlist page |
| LEFT | Previous Mixer bank |
| RIGHT | Next Mixer bank |

### Playlist

| Button | Function |
|---|---|
| MUTE | Toggle mute on the selected Playlist track |
| SOLO | Toggle solo on the selected Playlist track |
| SELECT | Select the first Playlist track on the current page |

### Transport and Patterns

| Button | Function |
|---|---|
| PLAY | Start / stop playback |
| RECORD | Toggle recording |
| STOP ALL | Stop playback and return to the beginning |
| CLIP STOP | Create a new empty pattern |

## LED Feedback

The pads use different colors to indicate their current state:

- **Purple** — available pattern or channel.
- **White** — selected pattern or channel.
- **Red** — muted Playlist track.
- **Pink** — active Playlist track.
- **Green** — selected Playlist track.

## Notes

- This script is designed for FL Studio 21.
- Some features depend on the availability of the corresponding methods in the FL Studio MIDI API.
- The Channel Rack must be manually set to the All group to access every channel.
- Playlist muting uses FL Studio's standard mute mechanism. Whether currently playing audio stops immediately may depend on the track content and routing.

---

## License

Add your preferred license here before publishing the repository.
