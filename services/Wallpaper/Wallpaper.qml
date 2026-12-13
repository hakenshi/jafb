pragma Singleton
import QtQuick
import Quickshell
import Quickshell.Io
import "./WallhavenTypes.qml" as Types
import qs.services

Singleton {
    id: root
    property string apiKey: Config.wallhavenApiKey
    property string apiUrl: `https://wallhaven.cc/api/search}`
    property string wallpaperDirectory: `${Quickshell.env("HOME")}/.wallpapers`


} 
