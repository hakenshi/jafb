import QtQuick
import QtQuick.Layouts
import Quickshell.Services.Pipewire
import qs.services
import qs.widgets.common as Common

RowLayout {
    id: root
    spacing: 6

    property int volume: Math.round(100 * Pipewire.defaultAudioSink.audio.volume)
    property bool isMuted: Pipewire.defaultAudioSink.audio.muted
    PwObjectTracker {
        objects: [Pipewire.defaultAudioSink]
    }

    Common.Icon {
        name: {
            if (isMuted || volume <= 0.01) {
                return "volume-x";
            }
            if (volume <= 30) {
                return "volume";
            }
            if (volume <= 70) {
                return "volume-1";
            }
            return "volume-2";
        }
        strokeWidth: 1.4
        strokeColor: Theme.fg
        fillColor: "transparent"
    }

    Common.Text {
        fontVariant: "sans"
        colorVariant: "secondary"
        text: `${root.volume}%`
    }
}
