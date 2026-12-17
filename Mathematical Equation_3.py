from manim import *
import numpy as np

# HELPERS
def get_arc_lines(graph, plane, dx=1, x_min=None, x_max=None, line_color=RED, line_width=3):
    """Creates arc segments along a function to visualize curve segments."""
    dots = VGroup()
    lines = VGroup()
    result = VGroup(dots, lines)

    x_range = np.arange(x_min, x_max, dx)
    colors = color_gradient([BLUE_B, GREEN_B], len(x_range))

    for x, color in zip(x_range, colors):
        p1 = Dot().move_to(plane.c2p(x, graph.underlying_function(x)))
        p2 = Dot().move_to(plane.c2p(x + dx, graph.underlying_function(x + dx)))
        dots.add(p1, p2)
        dots.set_fill(colors, opacity=0.8)

        line = Line(p1.get_center(), p2.get_center(), stroke_color=line_color, stroke_width=line_width)
        lines.add(line)

    return result

class One(ThreeDScene):
    def construct(self):
        """Demonstrates a 3D prism and its net unfolding."""
        l, w, h = 2, 4, 1
        rect_prism = Prism(dimensions=[l, w, h]).to_edge(LEFT, buff=1)

        kwargs = {"stroke_color": BLUE_D, "fill_color": BLUE_B, "fill_opacity": 0.8}
        bottom = Rectangle(width=w, height=l, **kwargs)
        s1 = Rectangle(height=h, width=w, **kwargs).next_to(bottom, UP, buff=0)
        s2 = Rectangle(height=h, width=w, **kwargs).next_to(bottom, DOWN, buff=0)
        l1 = Rectangle(height=l, width=h, **kwargs).next_to(bottom, LEFT, buff=0)
        l2 = Rectangle(height=l, width=h, **kwargs).next_to(bottom, RIGHT, buff=0)
        top = Rectangle(width=w, height=l, **kwargs).next_to(s1, UP, buff=0)
        net = VGroup(top, bottom, s1, s2, l1, l2).rotate(-PI / 2).to_edge(RIGHT, buff=1)

        arrow = Line(start=rect_prism.get_right(), end=net.get_left(), buff=0.2).add_tip()

        self.set_camera_orientation(phi=45 * DEGREES, theta=-45 * DEGREES)
        self.begin_ambient_camera_rotation()
        self.play(Create(rect_prism))
        self.play(LaggedStart(Create(arrow), Transform(rect_prism.copy(), net)), run_time=2, lag_ratio=0.5)
        self.wait()
        self.stop_ambient_camera_rotation()
        self.play(FadeOut(Group(*self.mobjects)))

        text = Tex("Surface Area of a Solid of Revolution?").to_edge(UP)
        self.play(Write(text))
        self.wait()
        self.play(FadeOut(text))

class ArcLength(Scene):
    def construct(self):
        """Visualizes arc length as dx -> 0."""
        axes = Axes(x_range=[0, 4.1, 1], x_length=5, y_range=[0, 3.1, 1], y_length=5).to_edge(LEFT).add_coordinates()
        labels = axes.get_axis_labels(x_label="x", y_label="f(x)")

        graph = axes.plot(lambda x: 0.25 * x ** 2, x_range=[0, 4], color=BLUE)
        dist = ValueTracker(1)

        dx = always_redraw(lambda: DashedLine(
            start=axes.c2p(2, graph.underlying_function(2)),
            end=axes.c2p(2 + dist.get_value(), graph.underlying_function(2)),
            stroke_color=GREEN,
        ))
        dx_brace = always_redraw(lambda: Brace(dx).next_to(dx, DOWN, buff=0.1))
        dx_text = always_redraw(lambda: MathTex("dx").set(width=0.3).next_to(dx_brace, DOWN, buff=0))

        dy = always_redraw(lambda: DashedLine(
            start=axes.c2p(2 + dist.get_value(), graph.underlying_function(2 + dist.get_value())),
            end=axes.c2p(2 + dist.get_value(), graph.underlying_function(2)),
            stroke_color=GREEN,
        ))
        dy_brace = always_redraw(lambda: Brace(dy, direction=RIGHT).next_to(dy, RIGHT, buff=0.1))
        dy_text = always_redraw(lambda: MathTex("dy").set(width=0.3).next_to(dy_brace, RIGHT, buff=0))

        dl = always_redraw(lambda: Line(
            start=axes.c2p(2, graph.underlying_function(2)),
            end=axes.c2p(2 + dist.get_value(), graph.underlying_function(2 + dist.get_value())),
            stroke_color=YELLOW,
        ))
        dl_brace = always_redraw(lambda: BraceBetweenPoints(point_1=dl.get_end(), point_2=dl.get_start()))
        dl_text = always_redraw(lambda: MathTex("dL").set(width=0.3).next_to(dl_brace, UP, buff=0).set_color(YELLOW))

        demo_mobjects = VGroup(dx, dx_brace, dx_text, dy, dy_brace, dy_text, dl, dl_brace, dl_text)

 
        helper_text = MathTex("dL \\approx \\text{ curve segment } \\text{ as } dx \\to 0").set(width=6).to_edge(UP)
        proof = VGroup(
            MathTex("dL^2 = dx^2 + dy^2"),
            MathTex("dL^2 = dx^2 (1 + (dy/dx)^2)"),
            MathTex("dL = \\sqrt{dx^2 (1 + (dy/dx)^2) }"),
            MathTex("dL = \\sqrt{1 + (dy/dx)^2 } dx")
        ).scale(0.8).arrange(DOWN, aligned_edge=LEFT).next_to(helper_text, DOWN, buff=0.25)

        self.add(axes, graph)
        self.play(Write(helper_text))
        self.wait()
        self.play(Write(proof), run_time=3)
        self.wait()
        self.add(demo_mobjects)
        self.play(dist.animate.set_value(0.5), run_time=5)
        self.wait()

class SurfaceAreaRevolution(ThreeDScene):
    def construct(self):
    
        axes = ThreeDAxes(
            x_range=[0, 4.1, 1], x_length=5, 
            y_range=[0, 4.1, 1], y_length=5, 
            z_range=[0, 4, 1], z_length=5
        )
        axes.add_coordinates()

        function = axes.plot(lambda x: 0.25 * x ** 2, x_range=[0, 4], color=YELLOW)
        e = ValueTracker(0) 
        surface = always_redraw(lambda: Surface(
            lambda u, v: axes.c2p(v, 0.25 * v ** 2 * np.cos(u), 0.25 * v ** 2 * np.sin(u)),  # Corrected mapping
            u_range=[0, e.get_value()],  # Corrected parameter range
            v_range=[0, 4],
            resolution=(20, 20),
            checkerboard_colors=[BLUE_B, BLUE_D]
        ))

        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        self.play(LaggedStart(Create(axes), Create(function)), run_time=3, lag_ratio=0.5)
        self.play(e.animate.set_value(2 * PI), run_time=5)  # Full 360° rotation
        self.wait()
