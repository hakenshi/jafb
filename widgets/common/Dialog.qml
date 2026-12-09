import QtQuick
import QtQuick.Controls
import Quickshell
import Quickshell.Wayland

import qs.services

PanelWindow {
    id: dialogRoot
    required implicitWidth
    required implicitHeight
    required visible
    property int horizontalPlacement: Qt.AlignHCenter
    property int verticalPlacement: Qt.AlignVCenter

    property int marginLeft: 0
    property int marginRight: 0
    property int marginTop: 0
    property int marginBottom: 0

    anchors {
        left: horizontalPlacement === Qt.AlignLeft
        right: horizontalPlacement === Qt.AlignRight
        top: verticalPlacement === Qt.AlignTop
        bottom: verticalPlacement === Qt.AlignBottom
    }

    margins {
        left: marginLeft
        right: marginRight
        top: marginTop
        bottom: marginBottom
    }

    exclusionMode: ExclusionMode.Normal

    WlrLayershell.layer: WlrLayer.Overlay
    WlrLayershell.keyboardFocus: WlrKeyboardFocus.Exclusive

    color: "transparent"

    BackgroundEffect.blurRegion: Region {
        item: frame
        radius: frame.radius
    }
    Rectangle {
        id: frame
        color: Qt.alpha(Theme.bg, 0.8)
        anchors.fill: parent
        focus: true
        Keys.onEscapePressed: dialogRoot.visible = false
        radius: 6
        border {
            color: Qt.alpha(Theme.accent, 0.3)
            width: 1
        }
    }
}
