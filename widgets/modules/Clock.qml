import QtQuick
import QtQuick.Layouts
import Quickshell
import qs.widgets.common as Common
import qs.services

ColumnLayout {
    id: clockRoot
    spacing: 0
    SystemClock {
        id: clock
        precision: SystemClock.Minutes
    }

    Common.Text {
        Layout.alignment: Qt.AlignRight
        text: Qt.formatTime(clock.date, "hh:mm")
        font {
            family: Theme.fontSans
            bold: true
            pixelSize: 12
        }
    }
    Common.Text {
        Layout.alignment: Qt.AlignRight
        text: Qt.formatDate(clock.date, "dd/MM/yyyy")
        color: Theme.surface
        font {
            family: Theme.fontSans
            pixelSize: 12
        }
    }
}
