from manim import *
import numpy as np

# Helpers
def get_arc_lines(graph, plane, dx=1, x_min=None, x_max=None, line_color=RED, line_width=3):
    dots = VGroup()
    lines = VGroup()
    result = VGroup(dots, lines)

    x_range = np.arange(x_min, x_max, dx)
    colors = color_gradient([BLUE_B, GREEN_B], len(x_range))

    for x, color in zip(x_range, colors):
        p1 = Dot().move_to(plane.coords_to_point(x, graph.underlying_function(x)))
        p2 = Dot().move_to(plane.coords_to_point(x + dx, graph.underlying_function(x + dx)))
        dots.add(p1, p2)
        dots.set_fill(colors, opacity=0.8)

        line = Line(
            p1.get_center(),
            p2.get_center(),
            stroke_color=line_color,
            stroke_width=line_width,
        )
        lines.add(line)
    return result

class SurfaceAreaRevolution(ThreeDScene):
    def construct(self):
        # Create axes
        axes = ThreeDAxes(
            x_range=[0, 5, 1],
            x_length=5,
            y_range=[-4, 4, 1],
            y_length=5,
            z_range=[-4, 4, 1],
            z_length=5
        ).to_edge(LEFT)
        function = lambda x: 0.25 * x**2
        graph = axes.plot(function, x_range=[0, 4], color=YELLOW)

        surface = always_redraw(
            lambda: ParametricFunction(
                lambda u: axes.c2p(
                    4 * np.cos(u),
                    4 * np.sin(u),
                    0.5 * u
                ),
                color=BLUE,
                t_range=[-3 * TAU, 3 * TAU]
            )
        )
        self.set_camera_orientation(phi=45 * DEGREES, theta=-45 * DEGREES)
        self.play(LaggedStart(Create(axes), Create(graph), Create(surface), run_time=4, lag_ratio=0.5))
        
        self.play(
            Rotating(VGroup(graph), axis=RIGHT, radians=2 * PI, about_point=axes.c2p(0, 0, 0)),
            run_time=5, rate_func=linear
        )
        self.wait(3)

        # Display formula for surface area of revolution
        formula = MathTex(r"SA = \int_{a}^{b} 2 \pi x \ dL").to_edge(UR, buff=0.2)
        self.play(Write(formula))
        self.wait(2)
        breakdown = VGroup(
            MathTex(r"dL = \sqrt{1 + (dy/dx)^2} dx"),
            MathTex(r"SA = \int_{0}^{4} 2 \pi x \sqrt{1 + (dy/dx)^2} dx"),
            MathTex(r"dy/dx = x/2"),
            MathTex(r"SA = \int_{0}^{4} 2 \pi x \sqrt{1 + (x^2 / 4)} dx")
        ).arrange(DOWN, aligned_edge=LEFT).to_edge(RIGHT, buff=0.5)
        # Show the integration breakdown
        
        for eq in breakdown:
            self.play(Write(eq))
            self.wait(1)
        
        # Show final surface area result
        final_result = MathTex(r"SA = 85.29 \text{ units}^2").next_to(breakdown, DOWN, buff=0.5)
        self.play(Write(final_result))
        self.wait(3)
