import QtQuick
import QtQuick.Layouts
import Quickshell.Networking
import qs.services
import qs.widgets.common as Common

ColumnLayout {
    id: networkRoot
    spacing: 4
    Common.Icon {
        name: {
            if (DeviceType.Wired) {
                return "ethernet";
            }
        }
        strokeWidth: 1.4
        fillColor: "transparent"
        strokeColor: Theme.fg
    }
}
