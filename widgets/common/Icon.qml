import QtQuick
import QtQuick.Shapes
import qs.services

Item {
    id: iconRoot
    required property string name
    property int size: 16
    property string fillColor: Theme.fg
    property string strokeColor: "transparent"
    property real strokeWidth: -1

    implicitWidth: iconRoot.size
    implicitHeight: iconRoot.size

    function resolveIcon(name: string): string {
        const fileName = /\.svg$/i.test(name) ? name : `${name}.svg`;
        const request = new XMLHttpRequest();
        request.open("GET", `qs:@/qs/assets/${encodeURIComponent(fileName)}`, false);
        request.send();
        if (request.status !== 200)
            return "";

        const path = /<path(?=\s)[^>]*?\sd\s*=\s*(?:"([^"]*)"|'([^']*)')/.exec(request.responseText);
        return path ? (path[1] ?? path[2]) : "";
    }

    Shape {
        id: iconImage
        fillMode: Shape.PreserveAspectFit
        verticalAlignment: Shape.AlignVCenter
        horizontalAlignment: Shape.AlignHCenter
        preferredRendererType: Shape.CurveRenderer
        anchors.fill: parent
        ShapePath {
            strokeWidth: iconRoot.strokeWidth
            strokeColor: iconRoot.strokeColor
            fillColor: iconRoot.fillColor
            PathSvg {
                path: iconRoot.resolveIcon(iconRoot.name)
            }
        }
    }
}
