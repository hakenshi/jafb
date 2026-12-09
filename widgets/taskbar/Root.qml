import QtQuick
import Quickshell
import qs.services

PanelWindow {
    id: root

    default property alias content: inner.data
    property int px: 10
    property int contentHeight: 30
    property int verticalPadding: 14
    implicitHeight: Utils.padding({ size: root.contentHeight, padding: root.verticalPadding })
    anchors {
        bottom: true
        left: true
        right: true
    }
    Rectangle {
        anchors {
            top: parent.top
            left: parent.left
            right: parent.right
        }
        height: 1
        color: Qt.alpha(Theme.surface, 0.2)
    }
    Item {
        id: inner
        anchors {
            fill: parent
            leftMargin: root.px
            rightMargin: root.px
        }
    }
}
