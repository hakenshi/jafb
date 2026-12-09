import QtQuick as QtQuick
import qs.services

QtQuick.Text {
    property string fontVariant: "mono"
    property string colorVariant: "primary"
    color: {
        if (colorVariant === "primary") {
            return Theme.fg;
        }
        if (colorVariant === "secondary") {
            return Theme.surface;
        }
        return Theme.fg;
    }
    font {
        weight: 600
        family: {
            if (fontVariant === "mono") {
                return Theme.fontMono;
            }
            if (fontVariant === "sans") {
                return Theme.fontSans;
            }
            return "mono";
        }
    }
}
