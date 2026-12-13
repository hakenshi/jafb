pragma Singleton

import QtQuick
import Quickshell
import Quickshell.Io

Singleton {
    id: config
    readonly property string wallhavenApiKey: jsonConfig.wallhavenApiKey
    FileView {
        id: configFile
        path: Quickshell.shellPath("config.json")
        watchChanges: true
        onFileChanged: reload()
        JsonAdapter {
            id: jsonConfig
            property string wallhavenApiKey: ""
        }
    }
}
