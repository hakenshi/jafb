pragma ComponentBehavior: Bound
pragma Singleton
import QtQuick
import Quickshell
import Quickshell.Io

Singleton {
    id: root

    readonly property var cli: ["env", `PYTHONPATH=${Quickshell.shellPath("scripts")}`, "python3", "-m", "wallhaven"]

    readonly property Feed api: Feed { flag: "--api" }
    readonly property Feed user: Feed { flag: "--user" }

    property bool busy: actionProc.running

    property string error: ""

    readonly property var toArgs: filters => Object.entries(filters ?? {}).reduce((acc, [k, v]) => acc.concat(`--${k}`, String(v)), [])

    function _run(proc: Process, args: var): void {
        proc.command = [...root.cli, ...args];
        proc.running = true;
    }

    readonly property var download: id => { actionProc.reload = true; root.error = ""; _run(actionProc, ["download", id]); }
    readonly property var apply: ref => { actionProc.reload = true; root.error = ""; _run(actionProc, ["set", ref]); }
    readonly property var updateApiKey: key => { actionProc.reload = false; root.error = ""; _run(actionProc, ["api-key", "--update", key]); }
    readonly property var deleteApiKey: () => { actionProc.reload = false; root.error = ""; _run(actionProc, ["api-key", "--delete"]); }

    component Feed: QtObject {
        id: feed
        required property string flag

        property var data: []
        property var meta: ({})
        property bool loading: _listProc.running
        property string error: ""
        readonly property bool hasMore: (meta.current_page ?? 1) < (meta.last_page ?? 1)

        property var _filters: ({})
        property int _page: 1
        property var _prefetched: null
        property bool _pendingCommit: false

        function load(filters: var): void {
            _filters = filters ?? {};
            _page = 1;
            _prefetched = null;
            _pendingCommit = false;
            _prefetchProc.running = false;
            error = "";
            root._run(_listProc, ["list", flag, ...root.toArgs(_filters)]);
        }

        function prefetch(): void {
            if (_prefetchProc.running || _prefetched || !hasMore) return;
            const next = Object.assign({}, _filters, { page: _page + 1 });
            if (meta.seed) next.seed = meta.seed;
            root._run(_prefetchProc, ["list", flag, ...root.toArgs(next)]);
        }

        function _commit(): void {
            const next = _prefetched;
            _prefetched = null;
            _pendingCommit = false;
            _page += 1;
            data = data.concat(next.data);
            meta = next.meta;
            prefetch();
        }

        function loadMore(): void {
            if (_prefetched) { _commit(); return; }
            if (!hasMore) return;
            _pendingCommit = true;
            prefetch();
        }

        readonly property Process _listProc: Process {
            stdout: StdioCollector {
                onStreamFinished: {
                    if (!this.text.trim()) return;
                    const res = JSON.parse(this.text);
                    feed.data = res.data;
                    feed.meta = res.meta;
                    feed.prefetch();
                }
            }
            stderr: StdioCollector { onStreamFinished: if (this.text.trim()) feed.error = this.text.trim() }
        }

        readonly property Process _prefetchProc: Process {
            stdout: StdioCollector {
                onStreamFinished: {
                    if (!this.text.trim() || feed._listProc.running) return;
                    feed._prefetched = JSON.parse(this.text);
                    if (feed._pendingCommit) feed._commit();
                }
            }
        }
    }

    Process {
        id: actionProc
        property bool reload: false
        stderr: StdioCollector { onStreamFinished: if (this.text.trim()) root.error = this.text.trim() }
        onExited: code => { if (code === 0 && reload) root.user.load(root.user._filters); }
    }
}
