from manim import *

# Helper Functions
def get_horizontal_line_to_graph(axes, function, x, width, color):
    """Creates a horizontal dashed line from y-axis to a function's point at x."""
    y_val = function.underlying_function(x)
    return VGroup(
        DashedLine(
            start=axes.c2p(0, y_val),
            end=axes.c2p(x, y_val),
            stroke_width=width,
            stroke_color=color,
        ),
        Dot().set_color(color).move_to(axes.c2p(x, y_val)),
    )

def get_arc_lines_on_function(graph, plane, dx=1, line_color=WHITE, line_width=1, x_min=None, x_max=None):
    """Creates small arc lines along a function for visualizing curve segments."""
    dots = VGroup()
    lines = VGroup()
    result = VGroup(dots, lines)
    
    x_range = np.arange(x_min, x_max, dx)
    colors = color_gradient([BLUE_B, GREEN_B], len(x_range))

    for x, color in zip(x_range, colors):
        try:
            p1 = Dot().scale(0.7).move_to(plane.c2p(x, graph.underlying_function(x)))
            p2 = Dot().scale(0.7).move_to(plane.c2p(x + dx, graph.underlying_function(x + dx)))
            dots.add(p1, p2)
            dots.set_fill(colors, opacity=0.8)

            line = Line(
                p1.get_center(),
                p2.get_center(),
                stroke_color=line_color,
                stroke_width=line_width,
            )
            lines.add(line)
        except Exception:
            continue  # Avoid errors for out-of-range values

    return result

class Derivatives(Scene):
    def construct(self):
        k = ValueTracker(-3)

        # Plane 1
        plane1 = NumberPlane(x_range=[-3, 4, 1], x_length=5, y_range=[-8, 9, 2], y_length=5)
        plane1.add_coordinates().shift(LEFT * 3.5)

        func1 = plane1.plot(lambda x: (1/3) * x ** 3, x_range=[-3, 3], color=RED_C)
        func1_lab = MathTex("f(x)=\\frac{1}{3} {x}^{3}").set(width=2.5).next_to(plane1, UP, buff=0.2).set_color(RED_C)

        moving_slope = always_redraw(
            lambda: plane1.get_secant_slope_group(
                x=k.get_value(),
                graph=func1,
                dx=0.05,
                secant_line_length=4,
                secant_line_color=YELLOW,
            )
        )

        dot = always_redraw(lambda: Dot().move_to(plane1.c2p(k.get_value(), func1.underlying_function(k.get_value()))))

        # Plane 2
        plane2 = NumberPlane(x_range=[-3, 4, 1], x_length=5, y_range=[0, 11, 2], y_length=5)
        plane2.add_coordinates().shift(RIGHT * 3.5)

        func2 = always_redraw(lambda: plane2.plot(lambda x: x ** 2, x_range=[-3, k.get_value()], color=GREEN))
        func2_lab = MathTex("f'(x)={x}^{2}").set(width=2.5).next_to(plane2, UP, buff=0.2).set_color(GREEN)

        moving_h_line = always_redraw(lambda: get_horizontal_line_to_graph(axes=plane2, function=func2, x=k.get_value(), width=4, color=YELLOW))

        # Slope Value Display
        slope_value_text = Tex("Slope value: ").next_to(plane1, DOWN, buff=0.1).set_color(YELLOW).add_background_rectangle()
        slope_value = always_redraw(
            lambda: DecimalNumber(num_decimal_places=1)
            .set_value(func2.underlying_function(k.get_value()))
            .next_to(slope_value_text, RIGHT, buff=0.1)
            .set_color(YELLOW)
        ).add_background_rectangle()

        # Animation sequence
        self.play(
            LaggedStart(
                DrawBorderThenFill(plane1),
                DrawBorderThenFill(plane2),
                Create(func1),
                Write(func1_lab),
                Write(func2_lab),
                run_time=5,
                lag_ratio=0.5,
            )
        )
        self.add(moving_slope, moving_h_line, func2, slope_value, slope_value_text, dot)
        self.play(k.animate.set_value(3), run_time=15, rate_func=linear)
        self.wait()

class AdditiveFunctions(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2.1, 1], x_length=12, y_range=[0, 7, 2], y_length=7)
        axes.add_coordinates().to_edge(DL, buff=0.25)

        func1 = axes.plot(lambda x: x ** 2, x_range=[0, 2], color=YELLOW)
        func2 = axes.plot(lambda x: x, x_range=[0, 2], color=GREEN)
        func3 = axes.plot(lambda x: x ** 2 + x, x_range=[0, 2], color=PURPLE_D)

        func1_lab = MathTex("y={x}^{2}").scale(0.8).next_to(func1, UR, buff=0).set_color(YELLOW)
        func2_lab = MathTex("y=x").scale(0.8).next_to(func2, UR, buff=0).set_color(GREEN)
        func3_lab = MathTex("y={x}^{2} + x").scale(0.8).next_to(func3, UR, buff=0).set_color(PURPLE_D)

        self.add(axes, func1, func2, func3, func1_lab, func2_lab, func3_lab)
        self.wait()

class ArcLength(Scene):
    def construct(self):
        axes = Axes(x_range=[-1, 4.1, 1], x_length=8, y_range=[0, 3.1, 1], y_length=6)
        axes.to_edge(DL).add_coordinates()
        labels = axes.get_axis_labels(x_label="x", y_label="f(x)")

        graph = axes.plot(lambda x: 0.1 * x * (x + 1) * (x - 3) + 1, x_range=[-1, 4], color=BLUE)

        # Constructing Line Integral
        dx_tracker = ValueTracker(1)
        line_integral = always_redraw(
            lambda: get_arc_lines_on_function(
                graph=graph,
                plane=axes,
                dx=dx_tracker.get_value(),
                x_min=-1,
                x_max=4,
                line_color=RED,
                line_width=5,
            )
        )

        # Animation
        self.add(axes, graph)
        self.wait()
        self.play(Create(line_integral))
        self.play(dx_tracker.animate.set_value(0.2), run_time=10)
        self.wait()
