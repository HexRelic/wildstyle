// SPDX-License-Identifier: MIT
// Wildstyle's login screen for SDDM. Copyright (c) 2026 HexRelic. MIT License. Colours and options are in theme.conf, next to this file.
// It uses nothing but QtQuick and SDDM's own components, and works with Qt 5 and Qt 6. If it had
// an error, SDDM would show its built-in screen instead.
import QtQuick 2.15
import SddmComponents 2.0

Rectangle {
    id: root
    width: 1280
    height: 800
    color: config.page

    // On a second monitor there is only the picture.
    readonly property bool main: typeof primaryScreen === "undefined" || primaryScreen
    readonly property real unit: Math.max(12, Math.min(18, height / 62))
    readonly property int corner: parseInt(config.radius) || 0
    readonly property int stroke: parseInt(config.stroke) || 1
    property int session: sessionModel.lastIndex
    property string note: ""

    TextConstants { id: words }

    function enter() {
        if (name.text === "") {
            name.forceActiveFocus()
            return
        }
        root.note = ""
        sddm.login(name.text, secret.text, root.session)
    }

    Connections {
        target: sddm
        function onLoginFailed() {
            secret.text = ""
            root.note = words.loginFailed
            shake.restart()
            secret.forceActiveFocus()
        }
    }

    Image {
        anchors.fill: parent
        visible: String(config.background) !== ""
        source: visible ? Qt.resolvedUrl(config.background) : ""
        fillMode: Image.PreserveAspectCrop
        asynchronous: true
    }

    component Words: Text {
        color: config.text
        font.family: config.font ? config.font : font.family
        font.pixelSize: root.unit
        renderType: Text.NativeRendering
    }

    // A field: its words when it is empty, a line in the accent colour when you type in it.
    component Field: Rectangle {
        property alias text: input.text
        property alias echo: input.echoMode
        property string hint: ""
        signal accepted()
        function forceActiveFocus() { input.forceActiveFocus() }
        function selectAll() { input.selectAll() }
        width: parent.width
        height: root.unit * 2.7
        radius: root.corner
        color: config.field
        border.width: input.activeFocus ? root.stroke + 1 : root.stroke
        border.color: input.activeFocus ? config.accent : config.line
        Words {
            anchors { left: parent.left; leftMargin: root.unit; verticalCenter: parent.verticalCenter }
            visible: input.text === "" && !input.activeFocus
            text: parent.hint
            color: config.typed
            opacity: 0.75
        }
        TextInput {
            id: input
            anchors { fill: parent; leftMargin: root.unit; rightMargin: root.unit }
            verticalAlignment: TextInput.AlignVCenter
            clip: true
            color: config.typed
            selectionColor: config.accent
            selectedTextColor: config.onAccent
            selectByMouse: true
            activeFocusOnTab: true
            font.family: config.font ? config.font : font.family
            font.pixelSize: root.unit * 1.1
            passwordCharacter: "\u2022"
            onAccepted: parent.accepted()
            Accessible.name: parent.hint
        }
    }

    component Press: Rectangle {
        id: press
        property string text: ""
        property bool strong: false
        signal clicked()
        width: label.implicitWidth + root.unit * 2
        height: root.unit * 2.5
        radius: root.corner
        activeFocusOnTab: true
        color: strong ? config.accent : area.containsMouse || activeFocus ? config.field : "transparent"
        border.width: activeFocus ? root.stroke + 1 : strong ? 0 : root.stroke
        border.color: activeFocus ? config.text : config.line
        Keys.onReturnPressed: clicked()
        Keys.onEnterPressed: clicked()
        Keys.onSpacePressed: clicked()
        Accessible.role: Accessible.Button
        Accessible.name: text
        Words {
            id: label
            anchors.centerIn: parent
            text: press.text
            color: press.strong ? config.onAccent : area.containsMouse || press.activeFocus ? config.typed : config.text
            font.bold: press.strong
        }
        MouseArea {
            id: area
            anchors.fill: parent
            hoverEnabled: true
            cursorShape: Qt.PointingHandCursor
            onClicked: press.clicked()
        }
    }

    // ---- the clock
    Column {
        visible: root.main
        x: card.x + (card.width - width) / 2
        y: Math.max(root.unit * 2, card.y / 2 - height / 2)
        Words {
            id: time
            anchors.horizontalCenter: parent.horizontalCenter
            font.pixelSize: root.unit * 4.6
            font.family: config.titleFont ? config.titleFont : (config.font ? config.font : font.family)
            color: "#ffffff"
            style: Text.Raised
            styleColor: "#66000000"
        }
        Words {
            id: day
            anchors.horizontalCenter: parent.horizontalCenter
            font.pixelSize: root.unit * 1.25
            color: "#ffffff"
            style: Text.Raised
            styleColor: "#66000000"
        }
        Timer {
            interval: 1000
            running: true
            repeat: true
            triggeredOnStart: true
            onTriggered: {
                var now = new Date()
                time.text = Qt.formatDateTime(now, config.clock)
                day.text = now.toLocaleDateString(Qt.locale(), Locale.LongFormat)
            }
        }
    }

    // ---- the box
    Rectangle {
        id: card
        visible: root.main
        width: root.unit * 26
        height: inside.implicitHeight + root.unit * 3.6
        x: config.place === "left" ? root.unit * 6 : config.place === "right" ? root.width - width - root.unit * 6 : (root.width - width) / 2
        y: (root.height - height) * 0.56
        radius: root.corner + 8
        color: config.card
        border.width: root.stroke
        border.color: config.line

        SequentialAnimation {
            id: shake
            NumberAnimation { target: inside; property: "anchors.horizontalCenterOffset"; to: 9; duration: 55 }
            NumberAnimation { target: inside; property: "anchors.horizontalCenterOffset"; to: -9; duration: 90 }
            NumberAnimation { target: inside; property: "anchors.horizontalCenterOffset"; to: 0; duration: 70 }
        }

        Column {
            id: inside
            width: parent.width - root.unit * 3.6
            anchors { horizontalCenter: parent.horizontalCenter; verticalCenter: parent.verticalCenter }
            spacing: root.unit * 0.9

            // Everybody who can log in, if there are a few. You can also type another name.
            Flow {
                width: parent.width
                spacing: root.unit * 0.5
                visible: users.count > 1
                Repeater {
                    id: users
                    model: userModel
                    delegate: Press {
                        required property var model
                        text: model.realName ? model.realName : model.name
                        strong: model.name === name.text
                        onClicked: {
                            name.text = model.name
                            secret.forceActiveFocus()
                        }
                    }
                }
            }
            Field {
                id: name
                hint: words.userName
                text: userModel.lastUser
                onAccepted: secret.forceActiveFocus()
            }
            Field {
                id: secret
                hint: words.password
                echo: TextInput.Password
                onAccepted: root.enter()
            }
            Words {
                width: parent.width
                visible: text !== ""
                wrapMode: Text.WordWrap
                color: config.warning
                text: keyboard.capsLock ? words.capslockWarning : root.note
            }
            Item {
                width: parent.width
                height: go.height
                // The session: a click takes the next one.
                Press {
                    id: pick
                    width: parent.width - go.width - root.unit * 0.8
                    onClicked: root.session = (root.session + 1) % Math.max(1, names.count)
                    Accessible.name: words.session
                    ListView {
                        id: names
                        anchors { fill: parent; margins: root.stroke }
                        model: sessionModel
                        currentIndex: root.session
                        interactive: false
                        clip: true
                        highlightMoveDuration: 120
                        highlightRangeMode: ListView.StrictlyEnforceRange
                        delegate: Item {
                            required property var model
                            width: names.width
                            height: names.height
                            Words {
                                anchors { left: parent.left; right: parent.right; margins: root.unit; verticalCenter: parent.verticalCenter }
                                text: parent.model.name
                                elide: Text.ElideRight
                            }
                        }
                    }
                }
                Press {
                    id: go
                    anchors.right: parent.right
                    strong: true
                    text: words.login
                    onClicked: root.enter()
                }
            }
        }
    }

    // ---- power
    Rectangle {
        visible: root.main && power.width > 0
        anchors { right: parent.right; bottom: parent.bottom; margins: root.unit * 1.4 }
        width: power.width + root.unit
        height: power.height + root.unit
        radius: root.corner + 4
        color: config.card
        Row {
            id: power
            anchors.centerIn: parent
            spacing: root.unit * 0.5
            Press { visible: sddm.canSuspend; text: words.suspend; onClicked: sddm.suspend() }
            Press { visible: sddm.canReboot; text: words.reboot; onClicked: sddm.reboot() }
            Press { visible: sddm.canPowerOff; text: words.shutdown; onClicked: sddm.powerOff() }
        }
    }

    Component.onCompleted: {
        if (name.text === "")
            name.forceActiveFocus()
        else
            secret.forceActiveFocus()
    }
}
