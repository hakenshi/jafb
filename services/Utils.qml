pragma Singleton
import Quickshell

Singleton {
    function padding(options: var): real {
        return options.size + 2 * options.padding;
    }
}
