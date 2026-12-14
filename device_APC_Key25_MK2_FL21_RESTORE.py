
# name=AKAI APC Key 25 MK2 - FL Studio 21 Custom
# url=https://www.image-line.com/fl-studio-learning-content/fl-studio-online-manual/html/midi_scripting.htm
# supportedDevices=APC Key 25 mk2,MIDIIN2 (APC Key 25 mk2)

import midi
import device
import playlist
import mixer
import patterns
import channels
import transport
import ui


# ============================================================
# CONFIGURATION
# ============================================================

BUS_TRACKS = [9, 10, 11, 12, 13, 14, 15, 16]

MIXER_BANK_START = 1
MIXER_BANK_SIZE = 8

KNOB_STEP = 1.0 / 127.0

LED_OFF = 0
LED_RED = 5
LED_AMBER = 12
LED_PURPLE = 48
LED_PINK = 56
LED_WHITE = 3

MODE_VOLUME = 0
MODE_PAN = 1
MODE_SEND = 2
MODE_DEVICE = 3

knob_mode = MODE_PAN
playlist_page = 0
mixer_bank_start = MIXER_BANK_START

channel_select_mode = False

_last_led = {}


# ============================================================
# PAD NOTES
# ============================================================

PAD_FIRST_COLUMN = (
    0x20, 0x18, 0x10, 0x08, 0x00
)

PAD_LAST_COLUMN = (
    0x27, 0x1F, 0x17, 0x0F, 0x07
)


# ============================================================
# BUTTON NOTES
# ============================================================

BTN_UP = 0x40
BTN_DOWN = 0x41
BTN_LEFT = 0x42
BTN_RIGHT = 0x43

BTN_VOLUME = 0x44
BTN_PAN = 0x45
BTN_SEND = 0x46
BTN_DEVICE = 0x47

BTN_STOP_ALL = 0x51
BTN_CLIP_STOP = 0x52
BTN_SOLO = 0x53
BTN_MUTE = 0x54
BTN_REC_ARM = 0x55
BTN_SELECT = 0x56

BTN_PLAY = 0x5B
BTN_RECORD = 0x5D
BTN_SHIFT = 0x62

KNOB_CC_FIRST = 0x30
KNOB_CC_LAST = 0x37


# ============================================================
# GENERAL HELPERS
# ============================================================

def _clamp(value, low=0.0, high=1.0):
    return max(low, min(high, value))


def _send_pad_led(note, color, force=False):

    note = int(note) & 0x7F
    color = max(0, min(127, int(color)))

    if not device.isAssigned():
        return

    if not force and _last_led.get(note) == color:
        return

    message = (
        (color << 16) |
        (note << 8) |
        0x96
    )

    device.midiOutMsg(message)
    _last_led[note] = color


def _clear_all_pad_leds():

    if not device.isAssigned():
        return

    for note in range(0x00, 0x28):

        message = (
            (LED_OFF << 16) |
            (note << 8) |
            0x96
        )

        device.midiOutMsg(message)

    _last_led.clear()


def _send_button_led(note, on):

    if device.isAssigned():

        device.midiOutMsg(
            0x9,
            0,
            note,
            1 if on else 0
        )


# ============================================================
# MIXER BANK
# ============================================================

def _shift_mixer_bank(direction):

    global mixer_bank_start

    try:
        track_count = mixer.trackCount()

    except Exception as exc:
        print('APC Mixer bank error:', exc)
        return

    max_start = max(0, track_count - MIXER_BANK_SIZE)

    new_start = mixer_bank_start + (
        direction * MIXER_BANK_SIZE
    )

    mixer_bank_start = max(
        0,
        min(max_start, new_start)
    )

    first_track = mixer_bank_start
    last_track = min(
        mixer_bank_start + MIXER_BANK_SIZE - 1,
        track_count - 1
    )

    try:

        first_name = (
            'Master'
            if first_track == 0
            else mixer.getTrackName(first_track)
        )

        last_name = (
            'Master'
            if last_track == 0
            else mixer.getTrackName(last_track)
        )

        ui.setHintMsg(
            'APC Mixer: tracks %d-%d (%s - %s)'
            % (
                first_track,
                last_track,
                first_name,
                last_name
            )
        )

    except Exception:

        ui.setHintMsg(
            'APC Mixer bank starts at track %d'
            % mixer_bank_start
        )


# ============================================================
# WINDOW CONTROL
# ============================================================

def _open_mixer():

    try:

        if ui.getVisible(midi.widMixer):

            ui.hideWindow(midi.widMixer)
            ui.setHintMsg('APC: Mixer closed')

        else:

            ui.showWindow(midi.widMixer)
            ui.setHintMsg('APC: Mixer opened')

    except Exception as exc:

        print('APC Mixer window error:', exc)


def _toggle_channel_rack():

    global channel_select_mode

    try:

        if ui.getVisible(midi.widChannelRack):

            ui.hideWindow(midi.widChannelRack)

            channel_select_mode = False

            ui.setHintMsg(
                'APC: Channel Rack closed - Pattern Mode'
            )

        else:

            ui.showWindow(midi.widChannelRack)

            channel_select_mode = True

            ui.setHintMsg(
                'APC: Channel Rack opened - Channel Mode'
            )

        _refresh_pad_leds(force=True)

    except Exception as exc:

        print('APC Channel Rack window error:', exc)


# ============================================================
# CHANNEL RACK MODE
# ============================================================

def _pad_to_channel(note):

    row = 4 - (note // 8)
    col = note % 8

    return row * 8 + col


def _select_channel_from_pad(note):

    try:

        channel_index = _pad_to_channel(note)

        # Uses the currently selected Channel Rack group.
        # Select "All" manually in FL Studio to access all channels.

        channel_count = channels.channelCount()

        if channel_index >= channel_count:
            return

        channels.selectOneChannel(channel_index)

        try:

            channel_name = channels.getChannelName(
                channel_index
            )

            ui.setHintMsg(
                'Channel %d: %s'
                % (
                    channel_index + 1,
                    channel_name
                )
            )

        except Exception:
            pass

        _refresh_pad_leds()

    except Exception as exc:

        print('APC Channel selection error:', exc)


# ============================================================
# PAD LED REFRESH
# ============================================================

def _refresh_pad_leds(force=False):

    if not device.isAssigned():
        return

    # CHANNEL RACK MODE

    if channel_select_mode:

        try:

            channel_count = channels.channelCount()

            for note in range(0x00, 0x28):

                channel_index = _pad_to_channel(note)

                if channel_index >= channel_count:

                    color = LED_OFF

                else:

                    selected = bool(
                        channels.isChannelSelected(
                            channel_index
                        )
                    )

                    color = (
                        LED_WHITE
                        if selected
                        else LED_PURPLE
                    )

                _send_pad_led(
                    note,
                    color,
                    force
                )

        except Exception as exc:

            print('APC Channel LED error:', exc)


    # PLAYLIST / PATTERN MODE

    else:

        # FIRST AND LAST COLUMNS

        for row in range(5):

            track_index = playlist_page * 5 + row + 1

            mute_note = PAD_FIRST_COLUMN[row]
            select_note = PAD_LAST_COLUMN[row]

            try:

                if track_index <= playlist.trackCount():

                    muted = bool(
                        playlist.isTrackMuted(track_index)
                    )

                    selected = bool(
                        playlist.isTrackSelected(track_index)
                    )

                    mute_color = (
                        LED_RED if muted else LED_PINK
                    )

                    select_color = (
                        21 if selected else LED_PINK
                    )

                else:

                    mute_color = LED_OFF
                    select_color = LED_OFF

            except Exception as exc:

                print('APC Playlist LED error:', exc)

                mute_color = LED_OFF
                select_color = LED_OFF

            _send_pad_led(mute_note, mute_color, force)
            _send_pad_led(select_note, select_color, force)


        # MIDDLE SIX COLUMNS: PATTERNS

        try:
            current_pattern = patterns.patternNumber()

        except Exception as exc:

            print('APC Pattern state error:', exc)
            current_pattern = -1

        for row in range(5):

            for col in range(1, 7):

                note = (0x20 - row * 8) + col
                pattern_number = row * 6 + col

                color = (
                    LED_WHITE
                    if pattern_number == current_pattern
                    else LED_PURPLE
                )

                _send_pad_led(note, color, force)


    # MODE BUTTONS

    for note, mode in (
        (BTN_VOLUME, MODE_VOLUME),
        (BTN_PAN, MODE_PAN),
        (BTN_SEND, MODE_SEND),
        (BTN_DEVICE, MODE_DEVICE)
    ):

        _send_button_led(note, knob_mode == mode)


# ============================================================
# PLAYLIST
# ============================================================

def _select_playlist_track(index):

    try:

        if 1 <= index <= playlist.trackCount():

            playlist.deselectAll()
            playlist.selectTrack(index)

            try:

                ui.setHintMsg(
                    'Playlist track %d: %s'
                    % (
                        index,
                        playlist.getTrackName(index)
                    )
                )

            except Exception:
                pass

    except Exception as exc:

        print('APC Playlist selection error:', exc)


def _selected_playlist_track():

    try:
        count = playlist.trackCount()

    except Exception:
        return playlist_page * 5 + 1

    for index in range(1, count + 1):

        try:

            if playlist.isTrackSelected(index):
                return index

        except Exception:
            break

    return playlist_page * 5 + 1


# ============================================================
# MUTE - EXPLICIT STATE CONTROL
# ============================================================

def _toggle_playlist_mute(index):

    try:

        if not (1 <= index <= playlist.trackCount()):
            return

        # FL Studio: toggle Playlist track mute
        playlist.muteTrack(index)

        ui.setHintMsg(
            'APC: Mute toggled on track %d' % index
        )

        _refresh_pad_leds(force=True)

    except Exception as exc:

        print('APC Mute error:', exc)


# ============================================================
# SOLO - EXPLICIT STATE CONTROL
# ============================================================

def _toggle_playlist_solo(index):

    try:

        if 1 <= index <= playlist.trackCount():
            playlist.soloTrack(index)

    except Exception as exc:

        print('APC Solo error:', exc)


# ============================================================
# PATTERNS
# ============================================================

def _select_pattern(number):

    try:

        if 1 <= number <= patterns.patternCount():
            patterns.jumpToPattern(number)

    except Exception as exc:

        print('APC Pattern selection error:', exc)


def _create_new_pattern():

    try:

        flags = getattr(
            midi,
            'FFNEP_DontPromptName',
            2
        )

        new_pattern = patterns.findFirstNextEmptyPat(
            flags
        )

        if new_pattern > 0:

            patterns.jumpToPattern(new_pattern)

            ui.setHintMsg(
                'APC: New Pattern %d'
                % new_pattern
            )

            _refresh_pad_leds(force=True)

        else:

            ui.setHintMsg(
                'APC: Could not find an empty pattern'
            )

    except Exception as exc:

        print('APC New Pattern error:', exc)


# ============================================================
# PAD INPUT
# ============================================================

def _handle_pad(note):

    # CHANNEL RACK MODE

    if channel_select_mode:

        _select_channel_from_pad(note)
        return True


    # FIRST COLUMN: MUTE

    if note in PAD_FIRST_COLUMN:

        row = PAD_FIRST_COLUMN.index(note)
        track_index = playlist_page * 5 + row + 1

        _toggle_playlist_mute(track_index)

        return True


    # LAST COLUMN: SELECT TRACK

    if note in PAD_LAST_COLUMN:

        row = PAD_LAST_COLUMN.index(note)
        track_index = playlist_page * 5 + row + 1

        _select_playlist_track(track_index)
        _refresh_pad_leds(force=True)

        return True


    # MIDDLE: PATTERNS

    for row in range(5):

        base = 0x20 - row * 8

        if base + 1 <= note <= base + 6:

            col = note - base
            pattern_number = row * 6 + col

            _select_pattern(pattern_number)
            _refresh_pad_leds()

            return True

    return False


# ============================================================
# KNOB MODES
# ============================================================

def _set_mode(mode):

    global knob_mode

    knob_mode = mode

    _refresh_pad_leds()

    try:

        names = (
            'VOLUME',
            'PAN',
            'SEND MIX',
            'DEVICE SEND'
        )

        ui.setHintMsg(
            'APC Key 25 MK2: ' + names[mode]
        )

    except Exception:
        pass


# ============================================================
# ENCODER
# ============================================================

def _decode_relative(value):

    value = int(value) & 0x7F

    if value == 0:
        return 0

    if value <= 63:
        return value

    return value - 128


def _adjust_knob(knob_index, raw_value):

    delta = _decode_relative(raw_value)

    if delta == 0:
        return

    amount = delta * KNOB_STEP


    # VOLUME

    if knob_mode == MODE_VOLUME:

        track = mixer_bank_start + knob_index

        try:

            if 0 <= track < mixer.trackCount():

                current = mixer.getTrackVolume(track)

                mixer.setTrackVolume(
                    track,
                    _clamp(current + amount),
                    midi.PIM_None
                )

        except Exception as exc:

            print('APC Volume error:', exc)


    # PAN

    elif knob_mode == MODE_PAN:

        track = mixer_bank_start + knob_index

        try:

            if 0 <= track < mixer.trackCount():

                current = mixer.getTrackPan(track)

                mixer.setTrackPan(
                    track,
                    _clamp(current + amount, -1.0, 1.0),
                    midi.PIM_None
                )

        except Exception as exc:

            print('APC Pan error:', exc)


    # SEND

    elif knob_mode == MODE_SEND:

        track = mixer.trackNumber()
        slot = knob_index

        try:

            if not hasattr(mixer, 'getPluginMixLevel'):
                raise RuntimeError(
                    'getPluginMixLevel is unavailable in this FL build.'
                )

            if not hasattr(mixer, 'setPluginMixLevel'):
                raise RuntimeError(
                    'setPluginMixLevel is unavailable in this FL build.'
                )

            if track >= 0 and mixer.isTrackPluginValid(track, slot):

                current = mixer.getPluginMixLevel(track, slot)

                mixer.setPluginMixLevel(
                    track,
                    slot,
                    _clamp(current + amount),
                    midi.PIM_None
                )

            else:

                print('APC SEND: no effect in slot', slot + 1)

        except Exception as exc:

            print('APC SEND error:', exc)


    # DEVICE SEND

    elif knob_mode == MODE_DEVICE:

        source = mixer.trackNumber()
        destination = BUS_TRACKS[knob_index]

        try:

            required = (
                'getRouteSendActive',
                'setRouteTo',
                'getRouteToLevel',
                'setRouteToLevel'
            )

            missing = [
                name for name in required
                if not hasattr(mixer, name)
            ]

            if missing:

                raise RuntimeError(
                    'Missing Mixer routing API: '
                    + ', '.join(missing)
                )

            if (
                source >= 0
                and destination < mixer.trackCount()
                and source != destination
            ):

                if not mixer.getRouteSendActive(source, destination):

                    mixer.setRouteTo(
                        source,
                        destination,
                        1,
                        True
                    )

                current = mixer.getRouteToLevel(
                    source,
                    destination
                )

                mixer.setRouteToLevel(
                    source,
                    destination,
                    _clamp(current + amount)
                )

                mixer.afterRoutingChanged()

            else:

                print(
                    'APC DEVICE: unavailable destination',
                    destination + 1
                )

        except Exception as exc:

            print('APC DEVICE error:', exc)


# ============================================================
# TRANSPORT
# ============================================================

def _stop_and_rewind():

    try:

        transport.stop()
        transport.setSongPos(0.0)

    except Exception:
        pass


# ============================================================
# FL STUDIO CALLBACKS
# ============================================================

def OnInit():

    global knob_mode
    global playlist_page
    global mixer_bank_start
    global channel_select_mode
    global _last_led

    knob_mode = MODE_PAN
    playlist_page = 0
    mixer_bank_start = MIXER_BANK_START
    channel_select_mode = False

    _last_led = {}

    _clear_all_pad_leds()
    _refresh_pad_leds(force=True)

    print('AKAI APC Key 25 MK2 custom script loaded.')

    print(
        'Output assigned=%s, port=%s'
        % (
            device.isAssigned(),
            device.getPortNumber()
        )
    )

    print(
        'Mixer bank starts at track %s'
        % mixer_bank_start
    )


def OnDeInit():

    global _last_led

    _clear_all_pad_leds()
    _last_led = {}


def OnMidiMsg(event):

    global playlist_page

    status = event.status & 0xF0
    note = event.data1
    value = event.data2

    is_note_on = (
        status == 0x90 and value > 0
    )

    is_note_off = (
        status == 0x80
        or (status == 0x90 and value == 0)
    )


    # ========================================================
    # ENCODER CC
    # ========================================================

    if (
        status == 0xB0
        and KNOB_CC_FIRST <= note <= KNOB_CC_LAST
    ):

        _adjust_knob(
            note - KNOB_CC_FIRST,
            value
        )

        event.handled = True
        return


    # ========================================================
    # NOTE OFF
    # ========================================================

    if is_note_off:

        if (
            0x00 <= note <= 0x27
            or note in (
                BTN_UP, BTN_DOWN, BTN_LEFT, BTN_RIGHT,
                BTN_VOLUME, BTN_PAN, BTN_SEND, BTN_DEVICE,
                BTN_CLIP_STOP, BTN_SOLO, BTN_MUTE,
                BTN_REC_ARM, BTN_SELECT, BTN_STOP_ALL,
                BTN_PLAY, BTN_RECORD, BTN_SHIFT
            )
        ):

            event.handled = True

        return


    if not is_note_on:
        return


    # ========================================================
    # PAD GRID
    # ========================================================

    if 0x00 <= note <= 0x27:

        if _handle_pad(note):
            event.handled = True

        return


    # ========================================================
    # UP / DOWN: PLAYLIST PAGES
    # ========================================================

    if note == BTN_UP:

        playlist_page = max(0, playlist_page - 1)

        _refresh_pad_leds(force=True)

        event.handled = True
        return


    if note == BTN_DOWN:

        try:

            max_page = max(
                0,
                (playlist.trackCount() - 1) // 5
            )

        except Exception:

            max_page = playlist_page + 1

        playlist_page = min(
            max_page,
            playlist_page + 1
        )

        _refresh_pad_leds(force=True)

        event.handled = True
        return


    # ========================================================
    # LEFT / RIGHT: MIXER BANKS
    # ========================================================

    if note == BTN_LEFT:

        _shift_mixer_bank(-1)

        event.handled = True
        return


    if note == BTN_RIGHT:

        _shift_mixer_bank(1)

        event.handled = True
        return


    # ========================================================
    # KNOB MODES
    # ========================================================

    if note == BTN_VOLUME:
        _set_mode(MODE_VOLUME)
        event.handled = True
        return

    if note == BTN_PAN:
        _set_mode(MODE_PAN)
        event.handled = True
        return

    if note == BTN_SEND:
        _set_mode(MODE_SEND)
        event.handled = True
        return

    if note == BTN_DEVICE:
        _set_mode(MODE_DEVICE)
        event.handled = True
        return


    # ========================================================
    # SOLO / MUTE
    # ========================================================

    if note == BTN_SOLO:

        _toggle_playlist_solo(
            _selected_playlist_track()
        )

        event.handled = True
        return


    if note == BTN_MUTE:

        _toggle_playlist_mute(
            _selected_playlist_track()
        )

        event.handled = True
        return


    # ========================================================
    # REC ARM: TOGGLE CHANNEL RACK
    # ========================================================

    if note == BTN_REC_ARM:

        _toggle_channel_rack()

        event.handled = True
        return


    # ========================================================
    # SELECT
    # ========================================================

    if note == BTN_SELECT:

        try:

            playlist.deselectAll()
            playlist.selectTrack(
                playlist_page * 5 + 1
            )

        except Exception:
            pass

        event.handled = True
        return


    # ========================================================
    # CLIP STOP: CREATE NEW PATTERN
    # ========================================================

    if note == BTN_CLIP_STOP:

        _create_new_pattern()

        event.handled = True
        return


    # ========================================================
    # STOP
    # ========================================================

    if note == BTN_STOP_ALL:

        _stop_and_rewind()

        event.handled = True
        return


    # ========================================================
    # PLAY
    # ========================================================

    if note == BTN_PLAY:

        try:

            transport.globalTransport(
                midi.FPT_Play,
                1,
                event.pmeflags
            )

        except Exception:

            try:

                if transport.isPlaying():
                    transport.stop()
                else:
                    transport.start()

            except Exception:
                pass

        event.handled = True
        return


    # ========================================================
    # RECORD
    # ========================================================

    if note == BTN_RECORD:

        try:

            transport.globalTransport(
                midi.FPT_Record,
                1,
                event.pmeflags
            )

        except Exception:

            try:
                transport.record()
            except Exception:
                pass

        event.handled = True
        return


    # ========================================================
    # SHIFT: TOGGLE MIXER
    # ========================================================

    if note == BTN_SHIFT:

        _open_mixer()

        event.handled = True
        return


# ============================================================
# REFRESH CALLBACKS
# ============================================================

def OnRefresh(flags):

    _refresh_pad_leds()


def OnIdle():

    # Preserve the correction for the problematic pad.

    if not channel_select_mode:

        _send_pad_led(
            0x09,
            LED_PURPLE,
            force=True
        )
