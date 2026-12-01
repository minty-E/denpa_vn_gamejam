label chapter_4_2:
    scene bg MMORPG CRYSTAL DUNGEON
    with Dissolve(1)
    with Pause(1)
    show sofmg creepy2 at mmo_loc(550)
    with Dissolve(1)

    sofiam "u need to stop wasting my revives"

    show shokoi despair sweat at mmo_lock(0)
    with Dissolve(1)

    shoko "nooooooooo i cant help it some of dese guys are so hard TT__TT"

    show sofmg fluster -sweat

    sofiam "if u die one more time tho ur fucked"

    sofiam "i wont b able to save u"

    hide sofmg
    hide shokoi
    with Dissolve(1)

    show spiderlily:
        yoffset 50
        xoffset 0
        zoom 0.75
    with Dissolve(1)
    
    # show shokoi despair sweat at mmo_loc(0)

    spiderlily "Grrr... Grrr..."

    show spiderlily:
        yoffset 150
        xoffset 0
        zoom 0.5
    show shokoi surp at mmo_lock(100, 280, zom=0.28)
    with Dissolve(1)
    with Pause(.5)
    show sofmg neutral at mmo_loc(550, -50, zom=0.5)
    with easeinright

    sofiam "omfg"

    sofiam "watch ur six"

    show shokoi dot:
        xoffset 160
    with easeinright
    show sofmg smile1
    shoko "my whuhhhhh >_<"

    scene bg MMORPG CRYSTAL DUNGEON
    show spiderlily:
        yoffset 240
        xoffset -200
        zoom 0.75
    show shokoi dot at mmo_lock(100, 280, zom=0.28)
    show sofmg neutral at mmo_loc(550, -50, zom=0.5)
    with Fade(0, 1, 1.5, color="#fff")
    show spiderlily:
        yoffset 240
        xoffset -200
        zoom 0.75    
    with hpunch
    hide spiderlily with moveoutbottom


    mmo_console "[[12:20:21AM] sofiamagandz30 has leveled up to 26!"

    mmo_console "[[12:20:22AM] 15 enemies left..."

    show shokoi mad

    shoko "i guess im juzt bad at playing today -_-"

    show shokoi rage at mmo_lock(60, 280, zom=0.28) with easeinleft

    shoko "ill show youuuu!!!"

    hide shokoi with moveoutleft

    show sofmg stress at mmo_loc(200, -50, zom=0.5) with easeinleft

    mmo_console "[[12:20:26AM] 14 enemies left..."

    mmo_console "[[12:20:34AM] 13 enemies left..."

    mmo_console "[[12:20:50AM] 10 enemies left..."

    mmo_console "[[12:20:51AM] shokoichan has leveled up to 42!"

    hide sofmg with Dissolve(1.5)
    with Pause(1.5)

    show shokoi smug at mmo_lock(120, 10, zom=0.5) with moveinleft

    shoko "im gunna defeat them aaaall ^_^"

    hide shokoi with moveoutright 

    mmo_console "[[12:20:56PM] 9 enemies left..."

    mmo_console "[[12:20:58PM] 7 enemies left..."

    mmo_console "[[12:21:00PM] 5 enemies left..."

    show shokoi lol at mmo_lock(0) with moveinbottom

    shoko "my ults ready!!!"

    show shokoi rage
    show sofmg mad at mmo_loc(550) with easeinright

    shoko "watch this!!!!!"

    scene bg MMORPG CRYSTAL DUNGEON
    with Fade(0.25, 1, 1.5, color="#94fbff")

    mmo_console "[[12:21:08PM] Quest clear! Gained 4549 EXP."

    mmo_console "[[12:21:08PM] shokoichan has leveled up to 43!"

    mmo_console "[[12:21:08PM] sofiamagandz30 has leveled up to 28!"

    mmo_console "[[12:21:09PM] Returning to World Hub in 20..."

    show shokoi smile at mmo_lock(0) with ComposeTransition(dissolve, after=easeinright)
    show sofmg silook at mmo_loc(550) with ComposeTransition(dissolve, after=easeinleft)
    

    shoko "otsukare sama ( ` ∇ ´ )"

    show shokoi smug cloud
    show sofmg sad

    shoko ">_< thats how they say tnx 4 da work in japan XD"

    show sofmg neutral 

    sofiam "k"

    hide sofmg with log_out

    mmo_console "[[12:21:12PM] sofiamagandz30 has left your party."

    $ textbox_style = "irl"

    stop music fadeout 8

    scene black with ComposeTransition(Dissolve(2),before=Pixellate(2, 15),after=Pixellate(2, 15))
    with Pause(3)

    return
