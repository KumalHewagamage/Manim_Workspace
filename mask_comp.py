from manim import *
import numpy as np

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class MaskComparison(Scene):
    def construct(self):
        # Palette
        VISIBLE_COL = "#00D4FF"  # Cyan (Allowed Attention)
        MASK_COL = "#FF00FF"     # Pink (Masked/Future)
        TEXT_COL = "#222222"
        
        # Grid parameters
        # Total tokens = 1 + 4 + 9 = 14 (r1, r2, r3)
        total_tokens = 14
        matrix_size = 2.8
        cell_size = matrix_size / total_tokens
        
        def get_scale_info(idx):
            if idx < 1: return 0  # r1
            if idx < 5: return 1  # r2
            return 2              # r3

        # 1. Title
        title = Text("Causal Mask Comparison: Standard AR vs. VAR", color=TEXT_COL).scale(0.55)
        title.to_edge(UP, buff=0.15)
        self.add(title)

        # --- LEFT SIDE: STANDARD AR MASK ---
        left_group = VGroup()
        left_bg = VGroup(*[
            Square(side_length=cell_size, stroke_width=0.5, color=GRAY_B)
            for _ in range(total_tokens**2)
        ]).arrange_in_grid(rows=total_tokens, cols=total_tokens, buff=0)
        
        ar_visible = VGroup()
        ar_masked = VGroup()
        
        for r in range(total_tokens):
            for c in range(total_tokens):
                cell = left_bg[r * total_tokens + c].copy().set_stroke(width=0)
                if c <= r:
                    cell.set_fill(VISIBLE_COL, opacity=0.8)
                    ar_visible.add(cell)
                else:
                    cell.set_fill(MASK_COL, opacity=0.15)
                    ar_masked.add(cell)
        
        left_lbl = Text("Standard AR (Token-wise)", color=TEXT_COL).scale(0.4).next_to(left_bg, UP, buff=0.2)
        left_group.add(left_bg, ar_visible, ar_masked, left_lbl)
        
        # --- RIGHT SIDE: VAR BLOCKWISE MASK ---
        right_group = VGroup()
        right_bg = VGroup(*[
            Square(side_length=cell_size, stroke_width=0.5, color=GRAY_B)
            for _ in range(total_tokens**2)
        ]).arrange_in_grid(rows=total_tokens, cols=total_tokens, buff=0)
        
        var_visible = VGroup()
        var_masked = VGroup()
        
        for r in range(total_tokens):
            target_scale = get_scale_info(r)
            for c in range(total_tokens):
                context_scale = get_scale_info(c)
                cell = right_bg[r * total_tokens + c].copy().set_stroke(width=0)
                
                if context_scale <= target_scale:
                    var_visible.add(cell.set_fill(VISIBLE_COL, opacity=0.8))
                else:
                    var_masked.add(cell.set_fill(MASK_COL, opacity=0.15))
        
        right_lbl = Text("VAR (Block-wise)", color=TEXT_COL).scale(0.4).next_to(right_bg, UP, buff=0.2)
        right_group.add(right_bg, var_visible, var_masked, right_lbl)

        # Layout
        VGroup(left_group, right_group).arrange(RIGHT, buff=2.5).shift(DOWN * 0.2)

        # 2. Animation
        self.play(FadeIn(left_bg), FadeIn(right_bg))
        self.play(Write(left_lbl), Write(right_lbl))
        
        # Animate filling the attention (allowed)
        self.play(
            FadeIn(ar_visible, lag_ratio=0.005),
            FadeIn(var_visible, lag_ratio=0.005),
            run_time=2
        )
        
        # Animate the masks
        self.play(FadeIn(ar_masked), FadeIn(var_masked), run_time=1)
        
        # 3. Structural Highlights
        ar_rect = SurroundingRectangle(ar_visible, color=VISIBLE_COL, buff=0.05)
        var_rect = SurroundingRectangle(var_visible, color=VISIBLE_COL, buff=0.05)
        
        diag_text = Text("Strict Linear Order", color=VISIBLE_COL).scale(0.3).next_to(left_bg, DOWN, buff=0.2)
        block_text = Text("Hierarchical Parallel Order", color=VISIBLE_COL).scale(0.3).next_to(right_bg, DOWN, buff=0.2)
        
        self.play(Create(ar_rect), Create(var_rect), Write(diag_text), Write(block_text))
        self.wait(3)