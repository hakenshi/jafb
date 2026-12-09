pragma Singleton
import Quickshell
import Quickshell.Io
import QtQuick

Singleton {
    id: theme

    // Atalhos semânticos
    readonly property color bg: wal.special.background
    readonly property color fg: wal.special.foreground
    readonly property color cursor: wal.special.cursor
    readonly property color accent: wal.colors.color4
    readonly property color surface: wal.colors.color8
    readonly property string wallpaper: wal.wallpaper
    readonly property string alpha: wal.alpha

    // Todas as 16 cores do Pywal (Theme.color0 .. Theme.color15)
    readonly property color color0: wal.colors.color0
    readonly property color color1: wal.colors.color1
    readonly property color color2: wal.colors.color2
    readonly property color color3: wal.colors.color3
    readonly property color color4: wal.colors.color4
    readonly property color color5: wal.colors.color5
    readonly property color color6: wal.colors.color6
    readonly property color color7: wal.colors.color7
    readonly property color color8: wal.colors.color8
    readonly property color color9: wal.colors.color9
    readonly property color color10: wal.colors.color10
    readonly property color color11: wal.colors.color11
    readonly property color color12: wal.colors.color12
    readonly property color color13: wal.colors.color13
    readonly property color color14: wal.colors.color14
    readonly property color color15: wal.colors.color15

    readonly property string fontSans: "Adawaita Sans"
    readonly property string fontMono: "JetBrainsMono Nerd Font"

    FileView {
        id: pywalFile
        path: Quickshell.env("HOME") + "/.cache/wal/colors.json"
        watchChanges: true
        onFileChanged: reload()

        JsonAdapter {
            id: wal
            property string wallpaper: ""
            property string alpha: "100"

            property JsonObject special: JsonObject {
                property color background: "#12161f"
                property color foreground: "#e6ecf5"
                property color cursor: "#e6ecf5"
            }

            property JsonObject colors: JsonObject {
                property color color0: "#12161f"
                property color color1: "#f27474"
                property color color2: "#4dd068"
                property color color3: "#f0b45a"
                property color color4: "#6cb6ff"
                property color color5: "#c792ea"
                property color color6: "#3fd9c4"
                property color color7: "#b6c2d6"
                property color color8: "#252e41"
                property color color9: "#f27474"
                property color color10: "#4dd068"
                property color color11: "#f0b45a"
                property color color12: "#6cb6ff"
                property color color13: "#c792ea"
                property color color14: "#3fd9c4"
                property color color15: "#e6ecf5"
            }
        }
    }
}
