from manim import *
import numpy as np

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class StructuralDegradation(Scene):
    def construct(self):
        # Configuration
        BLUE_PAL = "#00D4FF"  # Center Token
        PROXIMITY_COL = "#FF8C00" # Orange (Neighbors)
        TEXT_COL = "#222222"
        GRID_SIZE = 4
        SQ_SIZE = 0.6
        
        # 1. 2D Grid (Left Side)
        grid = VGroup(*[
            Square(side_length=SQ_SIZE, color=TEXT_COL, stroke_width=2)
            for _ in range(GRID_SIZE**2)
        ]).arrange_in_grid(rows=GRID_SIZE, cols=GRID_SIZE, buff=0.1)
        grid.to_edge(LEFT, buff=1.5).shift(DOWN*0.2)
        
        grid_title = Text("Spatial Locality in 2D", color=TEXT_COL).scale(0.4).next_to(grid, UP, buff=0.3)
        
        # Select center-ish token (Index 5 in 4x4) and its neighbors (1, 4, 6, 9)
        target_idx = 5
        neighbor_indices = [1, 4, 6, 9] # Top, Left, Right, Bottom
        
        xt_box = grid[target_idx].copy().set_fill(BLUE_PAL, opacity=0.8).set_stroke(BLUE_PAL, 4)
        neighbors_2d = VGroup(*[
            grid[i].copy().set_fill(PROXIMITY_COL, opacity=0.6).set_stroke(PROXIMITY_COL, 3)
            for i in neighbor_indices
        ])
        
        # 2. 1D Sequence (Right Side)
        seq_line = Line(LEFT * 4, RIGHT * 4, color=GRAY_B, stroke_width=1).shift(RIGHT * 3.5 + DOWN * 0.5)
        seq_title = Text("Disrupted Locality in 1D Sequence", color=TEXT_COL).scale(0.4).next_to(seq_line, UP, buff=1.5)

        # --- ANIMATION ---
        self.add(grid, grid_title)
        self.play(FadeIn(xt_box), Create(neighbors_2d))
        self.wait(0.5)
        
        # Highlight proximity with small arrows
        prox_arrows = VGroup(*[
            DoubleArrow(xt_box.get_center(), neighbors_2d[i].get_center(), color=PROXIMITY_COL, stroke_width=3, tip_length=0.1)
            for i in range(4)
        ])
        self.play(Create(prox_arrows))
        self.wait(1)

        # 3. Create Flattened Sequence
        # All squares 0-15
        flattened_sqs = VGroup(*[
            Square(side_length=0.35, color=GRAY_C, stroke_width=1)
            for _ in range(GRID_SIZE**2)
        ]).arrange(RIGHT, buff=0.1).move_to(seq_line)

        # Highlight target and neighbors in the 1D list
        xt_1d = flattened_sqs[target_idx].set_fill(BLUE_PAL, opacity=0.8).set_stroke(BLUE_PAL, 2)
        neighbors_1d = VGroup(*[
            flattened_sqs[i].set_fill(PROXIMITY_COL, opacity=0.6).set_stroke(PROXIMITY_COL, 2)
            for i in neighbor_indices
        ])

        # Animate the "Spread"
        self.play(
            ReplacementTransform(grid.copy(), flattened_sqs),
            ReplacementTransform(xt_box.copy(), xt_1d),
            ReplacementTransform(neighbors_2d.copy(), neighbors_1d),
            FadeOut(prox_arrows),
            run_time=2
        )

        # Highlight the distance degradation
        dist_brace = BraceBetweenPoints(neighbors_1d[0].get_top(), neighbors_1d[-1].get_top(), color=RED, buff=0.2)
        # Nudge the brace downward to avoid overlapping the flattened squares
        dist_brace.shift(DOWN * 0.18)
        dist_text = Text("Neighbors Spread Far Apart", color=RED).scale(0.3).next_to(dist_brace, DOWN, buff=0.05)

        self.play(Create(dist_brace), Write(dist_text))
        
        # Pulse the neighbors to show the location
        self.play(Indicate(neighbors_1d, color=PROXIMITY_COL), run_time=1.5)
        
        self.wait(2)