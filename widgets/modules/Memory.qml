import QtQuick
import QtQuick.Layouts
import Quickshell.Io
import qs.services
import qs.widgets.common as Common

RowLayout {
    id: memoryRoot
    spacing: 6

    property int memoryUsage: {
        const lines = memoryInfo.text().split("\n");
        const total = lines.find(line => line.startsWith("MemTotal:"));
        const available = lines.find(line => line.startsWith("MemAvailable:"));
        if (!total || !available)
            return 0;

        const totalMemory = parseInt(total.split(":")[1], 10);
        const availableMemory = parseInt(available.split(":")[1], 10);
        if (!(totalMemory > 0) || !Number.isFinite(availableMemory))
            return 0;

        return Math.round(100 * (totalMemory - availableMemory) / totalMemory);
    }

    FileView {
        id: memoryInfo
        path: "/proc/meminfo"
    }

    Timer {
        interval: 2000
        running: true
        repeat: true
        onTriggered: memoryInfo.reload()
    }

    Common.Icon {
        name: "memory"
        strokeWidth: 1.4
        fillColor: "transparent"
        strokeColor: Theme.fg
    }

    Common.Text {
        colorVariant: "secondary"
        fontVariant: "sans"
        text: `${memoryRoot.memoryUsage}%`
    }
}
