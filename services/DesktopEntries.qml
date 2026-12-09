pragma Singleton
import Quickshell as QS

QS.Singleton {
    id: desktopEntries

    readonly property list<QS.DesktopEntry> apps: QS.DesktopEntries.applications.values

    function search(query: string): list<QS.DesktopEntry> {
        const text = query.toLowerCase();
        return desktopEntries.apps.filter(app => app.name.toLowerCase().includes(text));
    }
}
