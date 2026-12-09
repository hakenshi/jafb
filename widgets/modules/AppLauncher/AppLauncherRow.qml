import Quickshell as QS
import Quickshell.Io
import Quickshell.Widgets
import QtQuick
import QtQuick.Effects
import QtQuick.Controls
import QtQuick.Layouts

import qs.widgets.common as Common
import qs.services as Services

Rectangle{
        id: appRow
        required property QS.DesktopEntry modelData
        readonly property bool isCurrent: ListView.isCurrentItem
        required property int index
        implicitWidth: ListView.view.width
        implicitHeight: 50
        color: appRow.isCurrent ? Qt.alpha(Services.Theme.accent, .2) : "transparent"
        radius: 10
        border {
            color: ListView.isCurrentItem ? Qt.alpha(Services.Theme.accent, 0.5) : "transparent"
        }
        MouseArea {
            id: rowMouse
            anchors.fill: parent
            hoverEnabled: true
            acceptedButtons: Qt.NoButton
            onEntered: appList.currentIndex = appRow.index
        }
        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 10
            anchors.rightMargin: 10
            spacing: 12
            IconImage {
                implicitSize: 32
                source: {
                    const icon = appRow.modelData.icon;
                    const fallback = "application-x-executable-symbolic";

                    if (icon.startsWith("/")) {
                        return `file://${icon.split("/").map(encodeURIComponent).join("/")}`;
                    }

                    return QS.Quickshell.iconPath(icon || fallback, fallback);
                }
            }
            Text {
                Layout.fillWidth: true
                text: appRow.modelData.name
                color: Services.Theme.fg
                font.pixelSize: 14
                elide: Text.ElideRight
            }
            Common.Button {
                visible: appRow.isCurrent
                color: Services.Theme.accent
                borderRadius: 6
                px: 5
                py: 10
                Common.Button.Label {
                    text: "Launch"
                    color: Services.Theme.fg
                }
            }
        }

        TapHandler {
            onTapped: runner.launch(appRow.modelData)
        }
    }
