image black_screen = Solid("#000000")
image cg imagination2 = Movie(play="assets/cgs/cg2imagination.webm", start_image=Solid("#1b0707"), loop=True)
image cg imagination3 = Movie(play="assets/cgs/cg3imagination.webm", start_image=Solid("#000000"), loop=True)
image cg_handshake_color = "assets/cgs/cg_handshake_color.png"
image cg_sofia_head = "assets/cgs/cg_sofia_head.png"

transform cg_hand_rest:
    align (0.5, 0.5)
    yoffset 0

transform cg_hand_pan_down:
    align (0.5, 0.5)
    yoffset 0
    ease 2.0 yoffset 190

transform cg_head_reveal:
    align (0.5, 0.5)
    alpha 0.0
    yoffset -10
    parallel:
        linear 0.35 alpha 1.0
    parallel:
        ease 2.0 yoffset 0

transform cg_head_jumpscare:
    pos (0.5, 0.5)
    anchor (0.46, 0.46)
    nearest True
    zoom 3.0

style cg_cap_window is default:
    background Solid("#000000")
    padding (20, 12)

style cg_cap_text is default:
    font "assets/fonts/MS Gothic.ttf"
    size 28
    color "#ffffff"
    kerning 0.5
    line_spacing 4

define CG2_LINES = [
    ("The only one",                            120,  60),
    ("it didn't eat was me,",                   230, 150),
    ("'cus I could breathe in the water",       160, 240),
    ("much like he can,",                       120, 330),
    ("so he recognized that I was a friend,",   130, 420),
    ("one of his species.",                     200, 510),
]

define CG2_LINES_HAND = [
    ("I smiled",                                434, 120),
    ("and shook the {i}siokoy{/i}'s hand,",     289, 620),
]

define CG2_LINES_BODY = [
    ("while Sofia's disembodied body floated",       170,  72),
    ("around spewing blood from the headless neck.", 150, 640),
]

init python:
    import re

    def cg_caption(i, txt, x, y, cps=22):
        box = Window(
            Text(txt, style="cg_cap_text", slow_cps=cps, xmaximum=860),
            style="cg_cap_window",
            pos=(x, y),
            anchor=(0, 0),
        )
        renpy.show(f"cgcap{i}", what=box, zorder=20)

    def cg_caption_clear():
        for tag in list(renpy.get_showing_tags()):
            if tag.startswith("cgcap"):
                renpy.hide(tag)

    def cg_caption_delay(txt, cps, gap):
        plain = re.sub(r"\{[^}]*\}", "", txt)
        return gap + len(plain) / float(cps)


label cg_captions(lines, cps=22, gap=0.7, clear=True):
    $ renpy.config.skipping = None
    if clear:
        $ cg_caption_clear()

    $ cg_i = 0
    while cg_i < len(lines):
        $ cg_txt, cg_x, cg_y = lines[cg_i]
        $ cg_caption(cg_i, cg_txt, cg_x, cg_y, cps)
        $ renpy.pause(cg_caption_delay(cg_txt, cps, gap))
        $ cg_i += 1

    return


label imagination_cg:
    $ renpy.config.skipping = None #@sofive: failsafe
    $ quick_menu = False

    nvl hide None
    nvl clear
    window hide None

    scene
    show cg imagination2
    with Fade(0.4, 0.0, 0.6, color="#000000")

    pause 0.8
    call cg_captions(CG2_LINES)

    scene black_screen
    with Dissolve(0.3)

    show cg imagination3 zorder 1
    show black_screen as cg_cover zorder 5
    $ renpy.pause(0.65, hard=True)
    hide cg_cover with Dissolve(0.45)

    pause 0.35
    call cg_captions(CG2_LINES_HAND)

    $ cg_caption_clear()
    hide cg imagination3
    show cg_handshake_color at cg_hand_rest zorder 3
    with Dissolve(1.0)

    pause 0.4

    # @sofive: reveal HERE
    show cg_sofia_head at cg_head_reveal zorder 2
    show cg_handshake_color at cg_hand_pan_down zorder 3
    $ renpy.pause(0.65, hard=True)

    call cg_captions(CG2_LINES_BODY)
    pause 0.35

    scene black_screen
    $ renpy.pause(0.25, hard=True)
    nvl clear

    n "In my little vision, I declared the siokoy my new best friend, and that he was now my new Pomorimo-friend."

    n "Even though that should've been a happy thing to think, I couldn't really feel happy about it at all."

    nvl hide None
    nvl clear
    window hide None

    #@sofive: jump scare options here
    $ renpy.config.skipping = None
    $ renpy.pause(0.20, hard=True)
    show cg_sofia_head at cg_head_jumpscare zorder 5
    $ renpy.pause(0.28, hard=True)

    scene black_screen
    $ renpy.pause(0.35, hard=True)
    $ quick_menu = True

    return
