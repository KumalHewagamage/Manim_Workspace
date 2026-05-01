from manim import *
import numpy as np

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class PremiseViolationRefined(Scene):
    def construct(self):
        # Configuration
        BLUE_PAL = "#00D4FF"   # Prefix
        PINK_PAL = "#FF00FF"   # Ignored Future
        PROXIMITY_COL = "#FF8C00" # Orange (Proximity Correlation)
        TEXT_COL = "#222222"
        GRID_SIZE = 5
        SQ_SIZE = 0.6
        
        # 1. 2D Grid Section
        grid = VGroup(*[
            Square(side_length=SQ_SIZE, color=TEXT_COL, stroke_width=2)
            for _ in range(GRID_SIZE**2)
        ]).arrange_in_grid(rows=GRID_SIZE, cols=GRID_SIZE, buff=0.05)
        grid.to_edge(LEFT, buff=1.0)
        
        grid_title = Text("2D Spatial Correlation", color=TEXT_COL).scale(0.4).next_to(grid, UP, buff=0.2)
        
        # Target Token xt (Center index 12)
        target_idx = 12
        xt_box = grid[target_idx].copy().set_fill(YELLOW, opacity=0.8).set_stroke(YELLOW, 4)
        xt_lbl = MathTex("x_t", color=BLACK).scale(0.5).move_to(xt_box)
        
        # Proximity Neighbors (Up, Down, Left, Right)
        # Prefix proximity: 7 (Above), 11 (Left)
        # Future proximity: 13 (Right), 17 (Below)
        prefix_neighbors = [7, 11]
        future_neighbors = [13, 17]
        
        neighbor_highlights = VGroup()
        for idx in prefix_neighbors:
            neighbor_highlights.add(grid[idx].copy().set_fill(PROXIMITY_COL, opacity=0.4).set_stroke(PROXIMITY_COL, 3))
        for idx in future_neighbors:
            neighbor_highlights.add(grid[idx].copy().set_fill(PROXIMITY_COL, opacity=0.4).set_stroke(PROXIMITY_COL, 3))

        # 2. 1D Sequence Section
        seq_line = Line(LEFT * 4, RIGHT * 4, color=GRAY_B, stroke_width=1).shift(RIGHT * 3 + DOWN * 0.5)
        seq_title = Text("1D AR Sequence", color=TEXT_COL).scale(0.4).next_to(seq_line, UP, buff=1.2)

        # --- ANIMATION ---
        self.add(grid, grid_title)
        self.play(FadeIn(xt_box), Write(xt_lbl))
        
        # Show Bidirectional Correlation in 2D using Proximity Color
        corr_arrows = VGroup(*[
            DoubleArrow(xt_box.get_center(), grid[idx].get_center(), color=PROXIMITY_COL, stroke_width=3, tip_length=0.1)
            for idx in prefix_neighbors + future_neighbors
        ])
        self.play(Create(neighbor_highlights), Create(corr_arrows))
        self.wait(1)
        
        # Flattening to 1D
        # We show Prefix (Blue), xt (Yellow), and specifically the 2 Related Future boxes (Pink)
        flattened_prefix = VGroup(*[
            Square(side_length=0.35, color=BLUE_PAL, fill_opacity=0.4, stroke_width=1)
            for _ in range(12)
        ]).arrange(RIGHT, buff=0.05).move_to(seq_line.get_left() + RIGHT * 2.2)
        
        # Highlight proximity boxes within the prefix
        flattened_prefix[7].set_fill(PROXIMITY_COL, opacity=0.8)
        flattened_prefix[11].set_fill(PROXIMITY_COL, opacity=0.8)

        xt_1d = Square(side_length=0.35, color=YELLOW, fill_opacity=0.8, stroke_width=2).next_to(flattened_prefix, RIGHT, buff=0.15)
        xt_1d_lbl = MathTex("x_t", color=BLACK).scale(0.3).move_to(xt_1d)
        
        # ONLY show the 2 related boxes for the ignored future correlation
        future_related = VGroup(
            Square(side_length=0.35, color=PINK_PAL, fill_opacity=0.6, stroke_width=2),
            Square(side_length=0.35, color=PINK_PAL, fill_opacity=0.6, stroke_width=2)
        ).arrange(RIGHT, buff=0.15).next_to(xt_1d, RIGHT, buff=0.4)
        
        fr_label1 = MathTex("x_{13}", color=PINK_PAL).scale(0.25).next_to(future_related[0], DOWN)
        fr_label2 = MathTex("x_{17}", color=PINK_PAL).scale(0.25).next_to(future_related[1], DOWN)

        self.play(
            ReplacementTransform(grid[:12].copy(), flattened_prefix),
            ReplacementTransform(xt_box.copy(), xt_1d),
            FadeIn(xt_1d_lbl),
            ReplacementTransform(grid[13].copy(), future_related[0]),
            ReplacementTransform(grid[17].copy(), future_related[1]),
            FadeOut(corr_arrows),
            run_time=1.5
        )
        
        # Labels
        v_text = Text("Used Prefix Neighbors", color=BLUE_PAL).scale(0.3).next_to(flattened_prefix, DOWN, buff=0.4)
        i_text = Text("Ignored Future Neighbors", color=PINK_PAL).scale(0.3).next_to(future_related, UP, buff=0.4)
        
        self.play(Write(v_text), Write(i_text), Write(fr_label1), Write(fr_label2))
        self.wait(2)