import QtQuick
import QtQuick.Layouts
import qs.services

Rectangle {
    id: root
    default property alias content: row.data
    property string variant: "default"
    property bool active: false
    property bool disabled: false
    property int px: 10
    property int py: 15
    property int spacing: 6
    property int borderRadius: 8
    signal clicked
    signal rightClicked

    component Icon: Text {
        font {
            family: Theme.fontMono
            pixelSize: 15
        }
        color: Theme.fg
    }

    component Label: Text {
        font {
            family: Theme.fontSans
            pixelSize: 15
            weight: Font.Medium
        }
        color: Theme.fg
    }
    implicitHeight: Utils.padding({
        size: row.implicitHeight,
        padding: root.px
    })
    implicitWidth: Utils.padding({
        size: row.implicitWidth,
        padding: root.py
    })

    radius: borderRadius

    opacity: disabled ? 0.45 : 1.0

    border {
        width: variant === "outline" ? 1 : 0
        color: active ? Theme.accent : Theme.surface
    }

    color: {
        if (disabled)
            return "transparent";
        if (mouse.pressed)
            return Qt.alpha(Theme.accent, 0.35);
        if (mouse.containsMouse)
            return Qt.alpha(Theme.fg, 0.10);

        return active ? Qt.alpha(Theme.accent, 0.2) : "transparent";
    }

    RowLayout {
        id: row
        anchors.centerIn: parent
        spacing: root.spacing
    }

    MouseArea {
        id: mouse
        hoverEnabled: true
        anchors.fill: parent
        enabled: !root.disabled
        cursorShape: root.disabled ? Qt.CrossCursor : Qt.PointingHandCursor
        acceptedButtons: Qt.LeftButton | Qt.RightButton
        onClicked: e => {
            if (e.button === Qt.RightButton)
                root.rightClicked();
            else
                root.clicked();
        }
    }
}
