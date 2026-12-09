import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import qs.widgets.common as Common
import qs.services as Services

TextField {
    id: search
    Layout.fillWidth: true
    placeholderText: "Search..."
    placeholderTextColor: Services.Theme.fg
    Keys.onUpPressed: {
        appList.decrementCurrentIndex();
        appList.positionViewAtIndex(appList.currentIndex, ListView.Contain);
    }
    Keys.onDownPressed: {
        appList.incrementCurrentIndex();
        appList.positionViewAtIndex(appList.currentIndex, ListView.Contain);
    }
    Keys.onEscapePressed: runner.visible = false
    onAccepted: {
        const app = runner.results[Math.max(0, appList.currentIndex)];
        if (app) {
            runner.launch(app);
        }
    }

    selectionColor: Services.Theme.accent
    selectedTextColor: Services.Theme.fg
    color: Services.Theme.fg
    leftPadding: searchIcon.anchors.leftMargin + searchIcon.width + 8
    Text {
        id: searchIcon
        text: "󰍉"
        anchors.left: search.left
        anchors.leftMargin: 10
        anchors.verticalCenter: search.verticalCenter
        font.pixelSize: 18
        color: Services.Theme.fg
    }

    background: Rectangle {
        implicitHeight: 42
        radius: 8
        color: Qt.alpha(Services.Theme.accent, .15)
        border.width: 1
        border.color: search.activeFocus ? Services.Theme.accent : Qt.alpha(Services.Theme.fg, 0.15)
    }
    font.pixelSize: 15
}
