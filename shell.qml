//@ pragma IconTheme Adwaita

import Quickshell
import Quickshell.Wayland
import QtQuick
import qs.widgets.taskbar as Taskbar
import qs.widgets.modules as Modules
import qs.widgets.modules.AppLauncher
import qs.widgets.common as Common
import qs.services

ShellRoot {
    id: root

    Connections {
        target: Quickshell
        function onReloadCompleted() {
            Quickshell.inhibitReloadPopup();
        }
        function onReloadFailed() {
            Quickshell.inhibitReloadPopup();
        }
    }

    Taskbar.Root {
        id: taskbarRoot
        color: Qt.alpha(Theme.bg, 0.8)
        BackgroundEffect.blurRegion: Region {
            item: taskbarRoot.contentItem
        }
        Taskbar.Start {
            Modules.StartMenu {}
            AppLauncher {}
        }
        Taskbar.Center {
            Modules.Workspaces {}
        }
        Taskbar.End {
            Modules.Internet {}
            Modules.Memory {}
            Modules.Volume {}
            Modules.Clock {}
        }
    }
}
