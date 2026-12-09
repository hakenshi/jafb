
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import qs.widgets.common as Common
import qs.services as Services

ListView {
    id: appList
    Layout.fillWidth: true
    Layout.fillHeight: true
    clip: true
    model: runner.results
    spacing: 4

    delegate: AppLauncherRow {
        id: appRow
    }

}
