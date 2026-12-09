import Quickshell as QS
import Quickshell.Io
import QtQuick
import QtQuick.Layouts

import qs.widgets.common as Common
import qs.services as Services

import "AppLauncher"

Common.Dialog {
    id: runner
    visible: false
    implicitWidth: 600
    implicitHeight: 500
    readonly property list<QS.DesktopEntry> results: Services.DesktopEntries.search(search.text)

    function launch(app: QS.DesktopEntry) {
        app.execute();
        runner.visible = false;
        search.text = "";
    }

    onVisibleChanged: {
        if (runner.visible) {
            search.forceActiveFocus();
        }
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 12
        AppLauncherSearch {
            id: search
        }
        AppLauncherSeparator {}
        AppLauncherList {
            id: appList
            model: runner.results
        }
    }

    IpcHandler {
        target: "runner"
        function toggle(): void {
            runner.visible = !runner.visible;
        }
    }
}
