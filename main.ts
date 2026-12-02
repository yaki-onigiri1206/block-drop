input.onButtonPressed(Button.A, function () {
    if (!(playerX == 0)) {
        playerX += -1
    }
})
input.onButtonPressed(Button.B, function () {
    if (!(playerX == 4)) {
        playerX += 1
    }
})
let score = 0
let drop: game.LedSprite = null
let dropX = 0
let playerX = 0
let dropSpeed = 1000
playerX = 2
let sprite = game.createSprite(2, 4)
basic.forever(function () {
    sprite.set(LedSpriteProperty.X, playerX)
})
basic.forever(function () {
    dropX = randint(0, 4)
    drop = game.createSprite(dropX, 0)
    for (let index = 0; index < 4; index++) {
        basic.pause(dropSpeed)
        drop.change(LedSpriteProperty.Y, 1)
    }
    if (playerX == dropX) {
        dropSpeed = dropSpeed / 1.1
        score += 1
        drop.delete()
    } else {
        game.pause()
        sprite.delete()
        basic.clearScreen()
        basic.showString("" + score)
        basic.pause(2000)
        control.reset()
    }
})
