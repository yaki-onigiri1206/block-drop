def on_button_pressed_a():
    global playerX
    if not (playerX == 0):
        playerX += -1
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global playerX
    if not (playerX == 4):
        playerX += 1
input.on_button_pressed(Button.B, on_button_pressed_b)

drop: game.LedSprite = None
dropX = 0
playerX = 0
score = 0
dropSpeed = 1000
playerX = 2
sprite = game.create_sprite(2, 4)

def on_forever():
    sprite.set(LedSpriteProperty.X, playerX)
basic.forever(on_forever)

def on_forever2():
    global dropX, drop, dropSpeed, score
    dropX = randint(0, 4)
    drop = game.create_sprite(dropX, 0)
    for index in range(4):
        basic.pause(dropSpeed)
        drop.change(LedSpriteProperty.Y, 1)
    if playerX == dropX:
        dropSpeed = dropSpeed / 1.1
        score += 1
        drop.delete()
    else:
        game.pause()
        sprite.delete()
        basic.clear_screen()
        basic.show_string("" + str((score)))
        basic.pause(2000)
        control.reset()
basic.forever(on_forever2)
