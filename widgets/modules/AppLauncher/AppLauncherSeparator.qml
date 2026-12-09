import QtQuick
import qs.services as Services

Item {
    Rectangle {
        implicitWidth: 575
        implicitHeight: 1
        border.width: 1
        border.color: Qt.alpha(Services.Theme.accent, .20)
    }
}
