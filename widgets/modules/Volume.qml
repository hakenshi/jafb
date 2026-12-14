import QtQuick
import QtQuick.Layouts
import Quickshell
import Quickshell.Services.Pipewire
import Quickshell.Wayland
import qs.services
import qs.widgets.common as Common

RowLayout {
    id: root
    property bool displayOsd: false
    spacing: 6
    property int volume: Math.round(100 * (Pipewire.defaultAudioSink?.audio.volume ?? 0))
    property bool isMuted: Pipewire.defaultAudioSink?.audio.muted
    readonly property string volumeIcon: {
        if (root.isMuted || root.volume <= 0) {
            return "󰖁";
        }
        if (root.volume <= 30) {
            return "󰕿";
        }
        if (root.volume <= 70) {
            return "󰖀";
        }
        return "󰕾";
    }
    PwObjectTracker {
        objects: [Pipewire.defaultAudioSink]
    }

    Connections {
        target: Pipewire.defaultAudioSink?.audio

        function onVolumeChanged() {
            root.displayOsd = true;
            timer.restart();
        }
    }

    Timer {
        id: timer
        interval: 1000
        onTriggered: root.displayOsd = false
    }
    LazyLoader {
        active: root.displayOsd
        PanelWindow {
            anchors.bottom: true
            margins {
                bottom: screen.height / 15
            }
            exclusiveZone: 0
            implicitWidth: 310
            implicitHeight: 45
            color: "transparent"
            mask: Region {}

    BackgroundEffect.blurRegion: Region {
        item: frame
        radius: frame.radius
    }
            Rectangle {
                id: frame
                anchors.fill: parent
                radius: height / 4
                color: Qt.alpha(Theme.color0, 0.8)
                border {
                    color: Qt.alpha(Theme.accent, .3)
                    width: 1
                }
                RowLayout {
                    anchors {
                        fill: parent
                        leftMargin: 15
                        rightMargin: 15
                    }
                    spacing: 8
                   Common.Text {
                        fontVariant: "mono"
                        font.pixelSize: 20
                        color: Theme.fg
                        text: root.volumeIcon
                    }
                    Rectangle {
                        Layout.fillWidth: true
                        implicitHeight: 5
                        radius: 4
                        color: Qt.alpha(Theme.accent, .3)
                        Rectangle {
                            color: Theme.accent
                            anchors {
                                left: parent.left
                                top: parent.top
                                bottom: parent.bottom
                            }
                            implicitWidth: parent.width * (Pipewire.defaultAudioSink.audio?.volume ?? 0)
                            radius: 10
                        }
                    }
                    Common.Text {
                        fontVariant: "sans"
                        font.pixelSize: 13
                        color: Theme.fg
                        text: `${volume}`
                        font.weight: 700
                    }
 
                }
            }
        }
    }
    Common.Text {
        fontVariant: "mono"
        font.pixelSize: 16
        color: Theme.fg
        text: root.volumeIcon
    }

    Common.Text {
        fontVariant: "sans"
        colorVariant: "secondary"
        text: `${root.volume}%`
    }
}
