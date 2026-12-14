pragma Singleton
import QtQml

QtObject {

    enum Purity {
        NONE = 0,
        NSFW = 1,
        SKETCHY = 2,
        SFW = 4,
        ALL = 7
    }

    enum Categories {
        NONE = 0,
        PEOPLE = 1,
        ANIME = 2,
        GENERAL = 4,
        ALL = 7
    }

    enum Sorting {
        DATE_ADDED,
        RELEVANCE,
        RANDOM,
        VIEWS,
        FAVORITES,
        TOPLIST
    }

    enum Order {
        ASC,
        DESC
    }

    readonly property Color palette: Color {}

    component Thumbs: QtObject {
        property string large: ""
        property string original: ""
        property string small: ""
    }

    component Tag: QtObject {
        property string tag_id: ""
        property string name: ""
        property string alias: ""
        property int purity: WallhavenTypes.Purity.NONE
    }

    component Color: QtObject {
        readonly property string maroon: "#660000"
        readonly property string darkRed: "#990000"
        readonly property string red: "#cc0000"
        readonly property string brickRed: "#cc3333"
        readonly property string pink: "#ea4c88"
        readonly property string purple: "#993399"
        readonly property string rebeccaPurple: "#663399"
        readonly property string indigo: "#333399"
        readonly property string blue: "#0066cc"
        readonly property string cerulean: "#0099cc"
        readonly property string teal: "#66cccc"
        readonly property string lime: "#77cc33"
        readonly property string green: "#669900"
        readonly property string darkGreen: "#336600"
        readonly property string olive: "#666600"
        readonly property string darkYellow: "#999900"
        readonly property string mustard: "#cccc33"
        readonly property string yellow: "#ffff00"
        readonly property string amber: "#ffcc33"
        readonly property string orange: "#ff9900"
        readonly property string darkOrange: "#ff6600"
        readonly property string copper: "#cc6633"
        readonly property string brown: "#996633"
        readonly property string darkBrown: "#663300"
        readonly property string black: "#000000"
        readonly property string gray: "#999999"
        readonly property string lightGray: "#cccccc"
        readonly property string white: "#ffffff"
        readonly property string charcoal: "#424153"
    }

    component Dimensions: QtObject {
        property int x: 0
        property int y: 0
        property string resolution: ""
    }

    component FileInfo: QtObject {
        property int size: 0
        property string type: ""
    }

    component Wallpaper: QtObject {
        id: wallpaper

        property string wallpaper_id: ""
        property string url: ""
        property int purity: WallhavenTypes.Purity.NONE
        property string category: "general"

        property Dimensions dimensions: Dimensions{}

        property FileInfo file: FileInfo {}

        property list<color> colors: []
        property string path: ""
        property Thumbs thumbs: Thumbs {}
        property list<Tag> tags: []
    }
}
