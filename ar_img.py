from manim import *

# Tight 4:1 aspect ratio with minimal border clearance
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class VisionARFull(Scene):
    def construct(self):
        # Configuration - Ultra Compact
        GRID_SIZE = 3
        SQUARE_SIDE = 0.7
        BUFF = 0.05
        PREFIX_COLOR = "#FF00FF"  # Pink
        GEN_COLOR = "#00D4FF"     # Blue
        TEXT_COLOR = BLACK
        
        # 1. Title - Pushed to absolute top
        title = Text("Next-Token Prediction (Standard AR)", color=TEXT_COLOR).scale(0.5)
        # Reduce top padding to tighten overall border spacing
        title.to_edge(UP, buff=0.06)
        self.add(title)

        # 2. Top Area: 2D Visual Token Map (Pushed Up)
        grid = VGroup(*[
            Square(side_length=SQUARE_SIDE, color=TEXT_COLOR, stroke_width=2)
            for _ in range(GRID_SIZE**2)
        ]).arrange_in_grid(rows=GRID_SIZE, cols=GRID_SIZE, buff=BUFF)
        # Push the grid higher to reduce bottom whitespace
        grid.shift(UP * 0.45)
        
        grid_label = Text("Image", color=TEXT_COLOR).scale(0.3)
        grid_label.next_to(grid, LEFT, buff=0.2)
        self.add(grid, grid_label)

        # 3. Bottom Area: 1D Sequence (Pushed Down)
        # (Removed long horizontal line; sequence will be shown as centered flattened tokens)

        def run_ar_step(num_prefix, target_index):
            # A. 2D Context Highlight
            scan_highlights = VGroup()
            for i in range(num_prefix):
                rect = grid[i].copy().set_fill(PREFIX_COLOR, opacity=0.3).set_stroke(PREFIX_COLOR, 2)
                scan_highlights.add(rect)
            
            self.play(FadeIn(scan_highlights), run_time=0.3)

            # B. Flattening Animation
            # Create flattened items, arrange them horizontally, then center under the grid
            flattened_group = VGroup()
            for i in range(num_prefix):
                # Increase flattened token size for better visibility
                item = Square(side_length=0.55, color=PREFIX_COLOR, stroke_width=1.5)
                item.set_fill(PREFIX_COLOR, opacity=0.4)
                flattened_group.add(item)

            # Arrange and center flattened sequence beneath the 2D grid with reduced gap
            flattened_group.arrange(RIGHT, buff=0.12)
            flattened_group.next_to(grid, DOWN, buff=0.3)

            self.play(
                ReplacementTransform(scan_highlights.copy(), flattened_group),
                run_time=0.5
            )

            # C. Prediction
            # Make generated token match the enlarged flattened tokens
            next_token_seq = Square(side_length=0.55, color=GEN_COLOR, stroke_width=3)
            next_token_seq.set_fill(GEN_COLOR, opacity=0.8)
            # Place the generated token to the right of the centered flattened group
            next_token_seq.next_to(flattened_group, RIGHT, buff=0.18)
            
            gen_label = Text("Next", color=GEN_COLOR).scale(0.25).next_to(next_token_seq, UP, buff=0.05)

            self.play(FadeIn(next_token_seq), Write(gen_label), run_time=0.3)
            self.wait(0.1)

            # D. Re-mapping to Grid
            token_in_grid = grid[target_index].copy().set_fill(GEN_COLOR, opacity=0.8).set_stroke(GEN_COLOR, 3)
            
            self.play(
                ReplacementTransform(next_token_seq, token_in_grid),
                FadeOut(gen_label),
                FadeOut(flattened_group),
                FadeOut(scan_highlights),
                run_time=0.5
            )
            
            # Persistent context update
            grid[target_index].set_fill(PREFIX_COLOR, opacity=0.2).set_stroke(PREFIX_COLOR, 1.5)
            self.add(token_in_grid.set_color(PREFIX_COLOR).set_fill(opacity=0.2))

        # Full sequence for tokens 5, 6, 7, 8, 9
        for prefix_count in range(4, 9):
            run_ar_step(prefix_count, prefix_count)
            self.wait(0.2)

        self.wait(2)