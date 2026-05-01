from manim import *
import numpy as np

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class BlockwiseAttentionFixedLabels(Scene):
    def construct(self):
        # Palette
        S1_COL = "#00D4FF"  
        S2_COL = "#0080FF"  
        S3_COL = "#004080"  
        MASK_COL = "#FF00FF" 
        TEXT_COLOR = "#222222"
        
        scale_colors = [S1_COL, S2_COL, S3_COL]
        res_list = [1, 2, 3] 
        
        # 1. Title - Absolute Top
        title = Text("Transformer Blockwise Causal Mask", color=TEXT_COLOR).scale(0.55)
        title.to_edge(UP, buff=0.15)
        self.add(title)

        # 2. 2D Scale Maps (Left)
        scale_maps = VGroup()
        for i, res in enumerate(res_list):
            grid = VGroup(*[
                Square(side_length=0.32, fill_opacity=0.8, fill_color=scale_colors[i], 
                       stroke_width=1.5, color=TEXT_COLOR)
                for _ in range(res**2)
            ]).arrange_in_grid(rows=res, cols=res, buff=0.06)
            
            lbl = MathTex(f"r_{i+1}", color=TEXT_COLOR).scale(0.45).next_to(grid, UP, buff=0.05)
            scale_maps.add(VGroup(grid, lbl))
        
        scale_maps.arrange(RIGHT, buff=0.45).to_edge(LEFT, buff=0.8).shift(DOWN*0.3)
        self.add(scale_maps)

        # 3. Matrix Sizing and Positioning - Shifted further DOWN to avoid title
        matrix_center = RIGHT * 1.5 + DOWN * 0.45 
        matrix_size = 2.4 # Reduced slightly to fit labels without overlap
        
        flat_keys = VGroup()
        for i, group in enumerate(scale_maps):
            for sq in group[0]:
                flat_keys.add(sq.copy().scale(0.55))
        
        flat_keys.arrange(RIGHT, buff=0.02)
        flat_keys.move_to(matrix_center + UP * (matrix_size/2 + 0.3))
        
        flat_queries = flat_keys.copy().arrange(DOWN, buff=0.02)
        flat_queries.move_to(matrix_center + LEFT * (matrix_size/2 + 0.35))

        self.play(
            ReplacementTransform(VGroup(*[g[0] for g in scale_maps]).copy(), flat_keys),
            ReplacementTransform(VGroup(*[g[0] for g in scale_maps]).copy(), flat_queries),
            run_time=1.5
        )

        # 4. Attention Matrix
        total_tokens = len(flat_keys)
        cell_size = matrix_size / total_tokens
        
        matrix_cells = []
        for r in range(total_tokens):
            for c in range(total_tokens):
                cell = Square(side_length=cell_size, stroke_width=0.8, color=GRAY_B)
                cell.move_to([flat_keys[c].get_center()[0], flat_queries[r].get_center()[1], 0])
                matrix_cells.append(cell)
        
        matrix_bg = VGroup(*matrix_cells)
        self.play(FadeIn(matrix_bg))

        # 5. Masking Logic
        def get_scale_info(idx):
            if idx < 1: return 0
            if idx < 5: return 1
            return 2

        visible_blocks = VGroup()
        masked_blocks = VGroup()

        for r in range(total_tokens):
            target_scale = get_scale_info(r)
            for c in range(total_tokens):
                context_scale = get_scale_info(c)
                idx = r * total_tokens + c
                cell_fill = matrix_cells[idx].copy().set_stroke(width=0)
                
                if context_scale <= target_scale:
                    cell_fill.set_fill(scale_colors[context_scale], opacity=0.85)
                    visible_blocks.add(cell_fill)
                else:
                    cell_fill.set_fill(MASK_COL, opacity=0.2)
                    masked_blocks.add(cell_fill)

        self.play(FadeIn(visible_blocks, lag_ratio=0.005), run_time=1.5)
        self.play(FadeIn(masked_blocks), run_time=1)

        # 6. Refined Labels - Positioned to avoid overlap
        q_label = Text("Queries", color=TEXT_COLOR).scale(0.35).rotate(90*DEGREES).next_to(flat_queries, LEFT, buff=0.3)
        k_label = Text("Keys (Context)", color=TEXT_COLOR).scale(0.35).next_to(flat_keys, UP, buff=0.1)
        
        # Highlight Scale 2 block
        s2_rect = SurroundingRectangle(VGroup(*[matrix_cells[r*total_tokens + c] for r in range(1,5) for c in range(5)]), 
                                       color=BLACK, buff=0, stroke_width=2.5)
        
        # Updated Text
        note = MathTex(r"r_2 \text{ tokens attend to } r_1, r_2", color=TEXT_COLOR).scale(0.45)
        note.next_to(matrix_bg, RIGHT, buff=0.6)
        
        self.play(Write(q_label), Write(k_label))
        self.play(Create(s2_rect), Write(note))
        self.wait(2)