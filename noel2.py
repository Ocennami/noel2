import math
import random
import turtle


def draw_rectangle(pen, x, y, width, height, fill_color, border_color=None):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    if border_color:
        pen.color(border_color, fill_color)
    else:
        pen.color(fill_color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)
    pen.end_fill()


def draw_star(pen, center_x, center_y, size, color="#ffd700"):
    pen.penup()
    pen.goto(center_x - size / 2, center_y + size * 0.16)
    pen.setheading(0)
    pen.pendown()
    pen.color("#fff59d", color)
    pen.begin_fill()
    for _ in range(5):
        pen.forward(size)
        pen.right(144)
    pen.end_fill()


def draw_ribbon_bow(pen, x, y, size, ribbon_color):
    pen.color(ribbon_color)
    pen.pensize(2)
    for angle in (35, 145):
        pen.penup()
        pen.goto(x, y)
        pen.setheading(angle)
        pen.pendown()
        pen.begin_fill()
        pen.circle(size, 90)
        pen.left(90)
        pen.circle(size, 90)
        pen.end_fill()
    pen.setheading(0)
    pen.pensize(1)


def draw_gift_box(pen, x, y, width, height, box_color, ribbon_color, has_hanger=False):
    if has_hanger:
        pen.penup()
        pen.goto(x + width / 2, y + height)
        pen.pendown()
        pen.color("#f5cba7")
        pen.pensize(1.5)
        pen.goto(x + width / 2, y + height + 9)
        pen.pensize(1)

    # Gift box body
    draw_rectangle(pen, x, y, width, height, box_color, "#fdfefe")

    # Vertical ribbon
    draw_rectangle(pen, x + width * 0.42, y, width * 0.16, height, ribbon_color)

    # Horizontal ribbon
    draw_rectangle(pen, x, y + height * 0.42, width, height * 0.16, ribbon_color)

    # Bow on top
    draw_ribbon_bow(pen, x + width / 2, y + height, max(4, width * 0.14), ribbon_color)


def draw_oval(pen, center_x, center_y, rx, ry, fill_color, border_color=None, steps=36):
    pen.penup()
    if border_color:
        pen.color(border_color, fill_color)
    else:
        pen.color(fill_color)
    for i in range(steps + 1):
        angle = 2 * math.pi * i / steps
        px = center_x + rx * math.cos(angle)
        py = center_y + ry * math.sin(angle)
        if i == 0:
            pen.goto(px, py)
            pen.pendown()
            pen.begin_fill()
        else:
            pen.goto(px, py)
    pen.end_fill()


def draw_polygon(pen, points, fill_color, border_color=None):
    pen.penup()
    pen.goto(points[0])
    pen.pendown()
    if border_color:
        pen.color(border_color, fill_color)
    else:
        pen.color(fill_color)
    pen.begin_fill()
    for pt in points[1:]:
        pen.goto(pt)
    pen.goto(points[0])
    pen.end_fill()


def draw_eye(pen, x, y, radius=2.6, has_lashes=False):
    pen.penup()
    pen.goto(x, y - radius)
    pen.pendown()
    pen.color("#1c2833")
    pen.begin_fill()
    pen.circle(radius)
    pen.end_fill()

    # Eye sparkle
    pen.penup()
    pen.goto(x - radius * 0.3, y + radius * 0.15)
    pen.pendown()
    pen.color("#ffffff")
    pen.begin_fill()
    pen.circle(radius * 0.35)
    pen.end_fill()

    if has_lashes:
        pen.color("#1c2833")
        pen.pensize(1.2)
        for dx, dy in ((radius * 0.9, radius * 0.8), (radius * 1.15, radius * 0.25)):
            pen.penup()
            pen.goto(x + radius * 0.5, y + radius * 0.3)
            pen.pendown()
            pen.goto(x + dx, y + dy)
        pen.pensize(1)


def draw_male_fox(pen, base_x, base_y):
    # Fluffy fox tail curving to the left
    draw_oval(pen, base_x - 24, base_y + 18, 17, 9, "#e67e22", "#ba4a00")
    draw_oval(pen, base_x - 36, base_y + 22, 8, 6, "#fef9e7")

    # Sitting body
    draw_oval(pen, base_x, base_y + 23, 21, 25, "#e67e22", "#ba4a00")
    draw_oval(pen, base_x, base_y + 22, 12, 17, "#fef9e7")

    # Front paws
    draw_oval(pen, base_x - 9, base_y + 4, 6, 4.5, "#4a2311")
    draw_oval(pen, base_x + 9, base_y + 4, 6, 4.5, "#4a2311")

    # Festive green bow tie (male detail)
    draw_polygon(
        pen,
        [
            (base_x, base_y + 42),
            (base_x - 10, base_y + 47),
            (base_x - 10, base_y + 37),
        ],
        "#1e8449",
    )
    draw_polygon(
        pen,
        [
            (base_x, base_y + 42),
            (base_x + 10, base_y + 47),
            (base_x + 10, base_y + 37),
        ],
        "#1e8449",
    )
    draw_oval(pen, base_x, base_y + 42, 3, 3, "#ffd700")

    # Pointed fox ears
    draw_polygon(
        pen,
        [(base_x - 19, base_y + 68), (base_x - 17, base_y + 88), (base_x - 4, base_y + 74)],
        "#e67e22",
        "#ba4a00",
    )
    draw_polygon(
        pen,
        [(base_x - 16, base_y + 71), (base_x - 15, base_y + 82), (base_x - 7, base_y + 74)],
        "#4a2311",
    )
    draw_polygon(
        pen,
        [(base_x + 19, base_y + 68), (base_x + 17, base_y + 88), (base_x + 4, base_y + 74)],
        "#e67e22",
        "#ba4a00",
    )
    draw_polygon(
        pen,
        [(base_x + 16, base_y + 71), (base_x + 15, base_y + 82), (base_x + 7, base_y + 74)],
        "#4a2311",
    )

    # Fox head and white cheeks
    draw_oval(pen, base_x, base_y + 60, 21, 17, "#e67e22", "#ba4a00")
    draw_oval(pen, base_x - 9, base_y + 54, 10, 7, "#fef9e7")
    draw_oval(pen, base_x + 9, base_y + 54, 10, 7, "#fef9e7")
    draw_oval(pen, base_x, base_y + 52, 8, 6, "#fef9e7")

    # Eyes, nose, and smile
    draw_eye(pen, base_x - 8, base_y + 62, radius=2.5, has_lashes=False)
    draw_eye(pen, base_x + 8, base_y + 62, radius=2.5, has_lashes=False)
    draw_oval(pen, base_x, base_y + 55, 3, 2.2, "#1c2833")
    pen.color("#4a2311")
    pen.pensize(1.2)
    pen.penup()
    pen.goto(base_x - 4, base_y + 50)
    pen.pendown()
    pen.goto(base_x, base_y + 48.5)
    pen.goto(base_x + 4, base_y + 50)
    pen.pensize(1)
    pen.setheading(0)


def draw_female_cat(pen, base_x, base_y):
    # Graceful curved tail extending to the right
    draw_oval(pen, base_x + 22, base_y + 15, 14, 6, "#fffaf0", "#cfd8dc")
    draw_oval(pen, base_x + 31, base_y + 21, 7, 5, "#fffaf0", "#cfd8dc")

    # Sitting body
    draw_oval(pen, base_x, base_y + 21, 18, 22, "#fffaf0", "#cfd8dc")
    draw_oval(pen, base_x, base_y + 20, 10, 14, "#ffffff")

    # Front paws
    draw_oval(pen, base_x - 7, base_y + 3.5, 5.5, 4, "#ffb6c1", "#f1948a")
    draw_oval(pen, base_x + 7, base_y + 3.5, 5.5, 4, "#ffb6c1", "#f1948a")

    # Pink collar with golden bell
    draw_rectangle(pen, base_x - 12, base_y + 38, 24, 4, "#ff6b81")
    draw_oval(pen, base_x, base_y + 37, 3.5, 3.5, "#ffd700", "#b7950b")

    # Cat ears
    draw_polygon(
        pen,
        [(base_x - 17, base_y + 64), (base_x - 14, base_y + 82), (base_x - 4, base_y + 70)],
        "#fffaf0",
        "#cfd8dc",
    )
    draw_polygon(
        pen,
        [(base_x - 14, base_y + 66), (base_x - 13, base_y + 77), (base_x - 6, base_y + 69)],
        "#ffb6c1",
    )
    draw_polygon(
        pen,
        [(base_x + 17, base_y + 64), (base_x + 14, base_y + 82), (base_x + 4, base_y + 70)],
        "#fffaf0",
        "#cfd8dc",
    )
    draw_polygon(
        pen,
        [(base_x + 14, base_y + 66), (base_x + 13, base_y + 77), (base_x + 6, base_y + 69)],
        "#ffb6c1",
    )

    # Cat head
    draw_oval(pen, base_x, base_y + 56, 19, 16, "#fffaf0", "#cfd8dc")

    # Pink hair bow on right ear (female detail)
    draw_ribbon_bow(pen, base_x + 12, base_y + 72, 4.5, "#ff4d6d")

    # Rosy cheeks, eyes with lashes, nose, and whiskers
    draw_oval(pen, base_x - 11, base_y + 52, 4, 2.5, "#ffb6c1")
    draw_oval(pen, base_x + 11, base_y + 52, 4, 2.5, "#ffb6c1")
    draw_eye(pen, base_x - 7, base_y + 58, radius=2.5, has_lashes=True)
    draw_eye(pen, base_x + 7, base_y + 58, radius=2.5, has_lashes=True)
    draw_polygon(
        pen,
        [(base_x - 2.5, base_y + 53), (base_x + 2.5, base_y + 53), (base_x, base_y + 50)],
        "#ff6b81",
    )

    # Kitty whiskers
    pen.color("#90a4ae")
    pen.pensize(1)
    for side in (-1, 1):
        for dy in (1.5, -1.5):
            pen.penup()
            pen.goto(base_x + side * 12, base_y + 52 + dy)
            pen.pendown()
            pen.goto(base_x + side * 23, base_y + 53 + dy * 1.5)
    pen.setheading(0)


def draw_snowflake_emblem(pen, center_x, center_y, radius=13):
    # Delicate 6-pointed crystalline snowflake
    pen.color("#bfefff")
    pen.pensize(1.8)
    for i in range(6):
        angle_deg = i * 60
        angle_rad = math.radians(angle_deg)
        tip_x = center_x + radius * math.cos(angle_rad)
        tip_y = center_y + radius * math.sin(angle_rad)

        pen.penup()
        pen.goto(center_x, center_y)
        pen.pendown()
        pen.goto(tip_x, tip_y)

        # Small V-branches near each tip
        branch_base_x = center_x + radius * 0.62 * math.cos(angle_rad)
        branch_base_y = center_y + radius * 0.62 * math.sin(angle_rad)
        for offset in (-35, 35):
            b_rad = math.radians(angle_deg + offset)
            pen.penup()
            pen.goto(branch_base_x, branch_base_y)
            pen.pendown()
            pen.goto(
                branch_base_x + radius * 0.32 * math.cos(b_rad),
                branch_base_y + radius * 0.32 * math.sin(b_rad),
            )

    pen.pensize(1)
    draw_oval(pen, center_x, center_y, 2.5, 2.5, "#ffd700")
    pen.setheading(0)


def draw_mascots(pen):
    # Male fox and female cat sitting side by side under the Christmas tree
    draw_male_fox(pen, 204, -184)
    draw_female_cat(pen, 266, -184)

    # Crystalline snowflake emblem above them
    draw_snowflake_emblem(pen, 235, -84, radius=13)


def draw_sky_and_snow(pen):
    # Snowy ground
    draw_rectangle(pen, -430, -340, 860, 205, "#e8f4fd")

    # Subtle snow horizon line
    pen.penup()
    pen.goto(-430, -135)
    pen.pendown()
    pen.color("#d6eaf8")
    pen.pensize(3)
    pen.goto(430, -135)
    pen.pensize(1)

    # Twinkling stars in the night sky
    star_positions = [
        (-340, 250, 12),
        (-260, 210, 9),
        (-190, 270, 11),
        (-135, 195, 8),
        (145, 215, 9),
        (210, 268, 12),
        (285, 220, 10),
        (350, 255, 13),
        (-310, 120, 8),
        (315, 130, 8),
    ]
    for sx, sy, size in star_positions:
        draw_star(pen, sx, sy, size, "#fff3b0")


def draw_christmas_tree(pen):
    # Tree trunk
    draw_rectangle(pen, -23, -145, 46, 55, "#5d4037", "#3e2723")

    # 4 layered pine tiers from bottom to top
    tiers = [
        (-150, -95, 300, 110, "#145a32"),
        (-120, -25, 240, 105, "#196f3d"),
        (-90, 40, 180, 95, "#1e8449"),
        (-60, 100, 120, 95, "#27ae60"),
    ]
    for left_x, base_y, base_width, height, color in tiers:
        pen.penup()
        pen.goto(left_x, base_y)
        pen.pendown()
        pen.color("#0e3d22", color)
        pen.begin_fill()
        pen.goto(left_x + base_width, base_y)
        pen.goto(0, base_y + height)
        pen.goto(left_x, base_y)
        pen.end_fill()

    # Golden garland curves
    pen.pensize(2)
    pen.color("#f9e79f")
    garlands = [
        ((-105, -55), (0, -72), (105, -55)),
        ((-80, 10), (0, -8), (80, 10)),
        ((-52, 72), (0, 56), (52, 72)),
    ]
    for start_pt, mid_pt, end_pt in garlands:
        pen.penup()
        pen.goto(start_pt)
        pen.pendown()
        pen.goto(mid_pt)
        pen.goto(end_pt)
    pen.pensize(1)

    # Top star
    draw_star(pen, 0, 208, 42, "#ffd700")


def draw_hanging_gifts(pen):
    # 8 mini gifts hanging on the tree
    hanging_gifts = [
        (-11, 115, 22, 18, "#e74c3c", "#f9e79f"),
        (-46, 52, 22, 20, "#3498db", "#ffffff"),
        (24, 56, 22, 20, "#9b59b6", "#ffd700"),
        (-68, -12, 24, 20, "#f39c12", "#c0392b"),
        (-12, -4, 24, 22, "#e84393", "#fdfefe"),
        (46, -14, 24, 20, "#1abc9c", "#f9e79f"),
        (-92, -78, 26, 22, "#c0392b", "#f1c40f"),
        (64, -76, 26, 22, "#2980b9", "#fadbd8"),
    ]
    for x, y, width, height, box_color, ribbon_color in hanging_gifts:
        draw_gift_box(pen, x, y, width, height, box_color, ribbon_color, has_hanger=True)


def draw_gift_pile(pen):
    # Back row of gifts under the tree
    back_row = [
        (-160, -152, 54, 44, "#922b21", "#f9e79f"),
        (-98, -150, 62, 52, "#2471a3", "#fdfefe"),
        (36, -150, 62, 50, "#7d3c98", "#f7dc6f"),
        (104, -152, 54, 42, "#d35400", "#fef9e7"),
    ]
    # Front row overlapping slightly to form a pile
    front_row = [
        (-132, -184, 56, 40, "#117a65", "#f9e79f"),
        (-60, -188, 68, 48, "#e74c3c", "#ffd700"),
        (18, -184, 56, 42, "#f1c40f", "#c0392b"),
        (82, -180, 50, 38, "#e84393", "#ffffff"),
    ]
    for x, y, width, height, box_color, ribbon_color in back_row + front_row:
        draw_gift_box(pen, x, y, width, height, box_color, ribbon_color, has_hanger=False)


def draw_greetings(pen):
    # Top title
    pen.penup()
    pen.goto(2, 263)
    pen.color("#7f6000")
    pen.write("MERRY CHRISTMAS", align="center", font=("Georgia", 24, "bold"))
    pen.goto(0, 265)
    pen.color("#ffd700")
    pen.write("MERRY CHRISTMAS", align="center", font=("Georgia", 24, "bold"))

    # Greeting card banner at the bottom
    draw_rectangle(pen, -335, -295, 670, 66, "#fffdf7", "#c0392b")
    pen.penup()
    pen.goto(-329, -289)
    pen.pendown()
    pen.color("#d4ac0d")
    pen.pensize(1.5)
    for _ in range(2):
        pen.forward(658)
        pen.left(90)
        pen.forward(54)
        pen.left(90)
    pen.pensize(1)

    # Main greeting message
    message = "Chúc bạn Thu Lan (Shi) một mùa Giáng sinh an lành"
    pen.penup()
    pen.goto(1, -274)
    pen.color("#d5dbdb")
    pen.write(message, align="center", font=("Georgia", 15, "bold italic"))
    pen.goto(0, -273)
    pen.color("#922b21")
    pen.write(message, align="center", font=("Georgia", 15, "bold italic"))


def create_snowflakes(count=40):
    snowflakes = []
    for _ in range(count):
        flake = turtle.Turtle()
        flake.hideturtle()
        flake.penup()
        flake.color("#ffffff")
        flake.shape("circle")
        flake.shapesize(random.uniform(0.15, 0.34))
        flake.goto(random.randint(-410, 410), random.randint(-310, 310))
        flake.speed(0)
        flake.showturtle()
        snowflakes.append(
            {
                "turtle": flake,
                "fall_speed": random.uniform(1.2, 2.8),
                "drift": random.uniform(-0.7, 0.7),
            }
        )
    return snowflakes


def animate_snow(screen, snowflakes):
    for flake in snowflakes:
        t = flake["turtle"]
        x = t.xcor() + flake["drift"] + random.uniform(-0.25, 0.25)
        y = t.ycor() - flake["fall_speed"]
        if y < -315:
            y = 315
            x = random.randint(-410, 410)
        t.goto(x, y)

    screen.update()
    screen.ontimer(lambda: animate_snow(screen, snowflakes), 30)


def draw_christmas_card():
    screen = turtle.Screen()
    screen.setup(width=840, height=660)
    screen.bgcolor("#071426")
    screen.title("Merry Christmas")

    # Show the turtle cursor moving and drawing each part of the card
    pen = turtle.Turtle()
    pen.shape("turtle")
    pen.shapesize(0.9, 0.9)
    pen.color("#ffd700")
    pen.speed(8)

    draw_sky_and_snow(pen)
    draw_christmas_tree(pen)
    draw_hanging_gifts(pen)
    draw_gift_pile(pen)
    draw_mascots(pen)
    draw_greetings(pen)

    pen.hideturtle()

    # Enable smooth falling snow animation after drawing completes
    screen.tracer(0)
    snowflakes = create_snowflakes(count=40)
    animate_snow(screen, snowflakes)

    screen.mainloop()


if __name__ == "__main__":
    draw_christmas_card()
