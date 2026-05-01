from manim import *
import numpy as np

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class VARScalePredictionFinal(Scene):
    def construct(self):
        # Palette mapping
        PREFIX_COLOR = "#00D4FF"  # Cyan
        TARGET_COLOR = "#FF00FF"  # Pink
        TEXT_COLOR = "#222222"
        
        # 1. Title - Absolute top
        title = Text("Visual Autoregressive (VAR): Next-Scale Prediction", color=TEXT_COLOR).scale(0.5)
        title.to_edge(UP, buff=0.1)
        self.add(title)

        # 2. Scale Visualization Area
        scales = [1, 2, 4, 8]
        # Reduced physical sizes slightly to ensure no overlap
        physical_sizes = [0.7, 0.9, 1.2, 1.5]
        scale_objs = VGroup()
        
        for idx, s in enumerate(scales):
            grid_size = physical_sizes[idx]
            sq_size = grid_size / s
            
            grid = VGroup(*[
                Square(side_length=sq_size, color=TEXT_COLOR, stroke_width=1)
                for _ in range(s**2)
            ]).arrange_in_grid(rows=s, cols=s, buff=0)
            
            label = MathTex(f"r_{idx+1}", color=TEXT_COLOR).scale(0.45).next_to(grid, UP, buff=0.1)
            res_txt = Text(f"{s}x{s}", color=GRAY).scale(0.25).next_to(grid, DOWN, buff=0.05)
            
            scale_objs.add(VGroup(grid, label, res_txt))

        # Center the grids horizontally and place them below title
        scale_objs.arrange(RIGHT, buff=0.9)
        scale_objs.next_to(title, DOWN, buff=0.2)
        self.add(scale_objs)

        # 3. Autoregressive Scale Equation
        # Created early for positioning but kept invisible
        eq = MathTex(
            "p(r_1, \dots, r_K)", "=", "\\prod_{k=1}^{K}", "p(", "r_k", "|", "r_1, \dots, r_{k-1}", ")",
            color=TEXT_COLOR
        ).scale(0.75) # Scaled down slightly more
        
        # Position the equation at the very bottom edge
        eq.to_edge(DOWN, buff=0.2)
        
        eq[4].set_color(TARGET_COLOR)   
        eq[6].set_color(PREFIX_COLOR)   
        
        # 4. Animation Loop
        for k in range(len(scales)):
            # "For scale k, use 1 to k-1 as prefix"
            if k > 0:
                self.play(
                    *[scale_objs[i][0].animate.set_fill(PREFIX_COLOR, opacity=0.3).set_color(PREFIX_COLOR)
                      for i in range(k)],
                    run_time=0.4
                )
            
            # Predict scale k
            target_grid = scale_objs[k][0]
            self.play(
                target_grid.animate.set_fill(TARGET_COLOR, opacity=0.7).set_color(TARGET_COLOR),
                Indicate(target_grid, color=TARGET_COLOR),
                run_time=0.7
            )
            self.wait(0.2)

        # 5. Final Equation reveal without jumping
        self.play(Write(eq))
        box = SurroundingRectangle(eq, color=TARGET_COLOR, buff=0.1, stroke_width=2)
        self.play(Create(box))
        self.wait(3)