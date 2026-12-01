label chapter_1_6:

    scene black
    hide fx_noise onlayer fx_transition
    nvl clear
    stop music fadeout 10

    shq "{cps=10}{shader=jitter}It’s scary{w=.5}, isn’t it[kw]"
    show CG1:
        alpha 0.5
    with Dissolve(2)
    shq "{cps=15}{shader=jitter}I’m scared, too[kw]{w=1} I’m scared of everything[kw]"
    show CG1:
        alpha 0.75
    with Dissolve(2)
    with Pause(1)
    hide CG1
    show CG SOFIA
    with Dissolve(1.5)
    $renpy.pause(3, hard=True)
    shq "{cps=30}{shader=jitter}Especially you!"



    scene black
    with Fade(3, 4, 0)
