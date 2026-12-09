import Quickshell.Hyprland
import QtQuick
import QtQuick.Layouts
import qs.widgets.common as Common
import qs.services

Item {
    id: root
    readonly property int activeIndex: Hyprland.workspaces.values.findIndex(w => w.focused)
    implicitWidth: row.implicitWidth
    implicitHeight: row.implicitHeight

    Item {
        readonly property Item activeButton: (root.activeIndex >= 0 && workspaceRepeater.count > root.activeIndex)
            ? workspaceRepeater.itemAt(root.activeIndex)
            : null
        visible: activeButton !== null
        x: activeButton ? activeButton.x : 0
        y: activeButton ? activeButton.y : 0
        width: activeButton ? activeButton.width : 0
        height: activeButton ? activeButton.height : 0
        // Behavior on x {
        //     NumberAnimation {
        //         duration: 400
        //         easing.type: Easing.OutCubic
        //     }
        // }
        Rectangle {
            id: bg
            property real stretch: 0
            anchors.centerIn: parent
            height: parent.height
            width: parent.width + stretch
            radius: 8
            color: Qt.alpha(Theme.accent, 0.2)
        }
    }

    // SequentialAnimation {
    //     id: stretchAnimation
    //     NumberAnimation {
    //         target: bg
    //         property: "stretch"
    //         to: 30
    //         duration: 150
    //         easing.type: Easing.OutQuad
    //     }
    //     NumberAnimation {
    //         target: bg
    //         property: "stretch"
    //         to: 0
    //         duration: 300
    //         easing.type: Easing.OutBack
    //     }
    // }

    RowLayout {
        id: row
        spacing: 4

        Repeater {
            id: workspaceRepeater
            model: Hyprland.workspaces
            Common.Button {
                id: ws
                required property HyprlandWorkspace modelData
                onClicked: ws.modelData.activate()
                Common.Button.Label {
                    text: ws.modelData.name
                    color: ws.modelData.focused ? Theme.fg : Theme.surface
                }
            }
        }
    }
}
