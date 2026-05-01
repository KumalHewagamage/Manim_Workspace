from manim import *
import numpy as np

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class SynchronizedQuantization(Scene):
    def construct(self):
        BLUE_PAL = "#00D4FF"
        PINK_PAL = "#FF00FF"
        TEXT_COL = "#222222"
        
        # ValueTracker to drive the synchronous animation
        time_tracker = ValueTracker(0)

        # Function for the distribution
        def distribution_func(x, t):
            return 0.5 * np.sin(x + t) + 0.3 * np.cos(2 * x - 0.8 * t) + 0.1 * np.sin(3.5 * x + 1.2 * t)

        # --- LEFT SIDE: CONTINUOUS ---
        cont_center = LEFT * 4 + DOWN * 0.4
        cont_strip = Rectangle(width=5.5, height=0.6, color=BLUE_PAL, fill_opacity=0.2, stroke_width=2)
        cont_strip.move_to(cont_center)
        
        axes_l = Axes(x_range=[0, 10], y_range=[-1, 1], x_length=5.5, y_length=1.5, 
                      axis_config={"include_tip": False, "color": GRAY_C})
        axes_l.move_to(cont_strip.get_center() + UP * 1.2)
        
        # Animated Curve
        curve = always_redraw(lambda: axes_l.plot(
            lambda x: distribution_func(x, time_tracker.get_value()), 
            color=BLUE_PAL, stroke_width=4
        ))
        
        cont_lbl = Text("Continuous Vector f", color=TEXT_COL, weight=BOLD).scale(0.45)
        cont_lbl.next_to(axes_l, UP, buff=0.3)

        # Animated Dual Arrow for Dim C - Placed below the strip
        dim_arrow_l = DoubleArrow(cont_strip.get_left() + DOWN*0.4, cont_strip.get_right() + DOWN*0.4, 
                                  color=GRAY, buff=0, stroke_width=3, tip_length=0.15)
        dim_text_l = MathTex("Dimension~C", color=GRAY).scale(0.4).next_to(dim_arrow_l, DOWN, buff=0.05)

        # --- RIGHT SIDE: DISCRETE ---
        disc_center = RIGHT * 4 + DOWN * 0.4
        disc_strip = Rectangle(width=5.5, height=0.6, color=PINK_PAL, fill_opacity=0.2, stroke_width=2)
        disc_strip.move_to(disc_center)
        
        axes_r = Axes(x_range=[0, 10], y_range=[-1, 1], x_length=5.5, y_length=1.5, 
                      axis_config={"include_tip": False, "color": GRAY_C})
        axes_r.move_to(disc_strip.get_center() + UP * 1.2)
        
        # Animated Discrete Bars
        def get_bars():
            t = time_tracker.get_value()
            steps = 20
            bar_group = VGroup()
            for i in range(steps):
                x_val = 10 / steps * i
                # Calculate value and quantize (round to nearest 0.4)
                raw_y = distribution_func(x_val, t)
                quantized_y = np.round(raw_y / 0.4) * 0.4
                bar = Line(axes_r.c2p(x_val, 0), axes_r.c2p(x_val, quantized_y), 
                           color=PINK_PAL, stroke_width=6)
                bar_group.add(bar)
            return bar_group

        bars = always_redraw(get_bars)
        
        disc_lbl = Text("Quantized Vector q", color=TEXT_COL, weight=BOLD).scale(0.45)
        disc_lbl.next_to(axes_r, UP, buff=0.3)

        # Animated Dual Arrow for Dim C - Placed below the strip
        dim_arrow_r = DoubleArrow(disc_strip.get_left() + DOWN*0.4, disc_strip.get_right() + DOWN*0.4, 
                                  color=GRAY, buff=0, stroke_width=3, tip_length=0.15)
        dim_text_r = MathTex("Dimension~C", color=GRAY).scale(0.4).next_to(dim_arrow_r, DOWN, buff=0.05)

        # --- ADD TO SCENE ---
        self.add(cont_strip, axes_l, curve, cont_lbl, dim_arrow_l, dim_text_l)
        self.add(disc_strip, axes_r, bars, disc_lbl, dim_arrow_r, dim_text_r)
        
        # Middle Quantize Label
        mid_arrow = Arrow(LEFT*0.6, RIGHT*0.6, color=GRAY_B, stroke_width=5).shift(DOWN*0.4)
        q_text = Text("Quantize", color=PINK_PAL, weight=BOLD).scale(0.3).next_to(mid_arrow, UP, buff=0.1)
        self.add(mid_arrow, q_text)

        # Run the animation
        self.play(time_tracker.animate.set_value(10), run_time=10, rate_func=linear)
        self.wait()