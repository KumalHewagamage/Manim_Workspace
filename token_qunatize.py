from manim import *
import numpy as np

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class TokenQuantizationRandomized(Scene):
    def construct(self):
        BLUE_PAL = "#00D4FF"
        PINK_PAL = "#FF00FF"
        TEXT_COL = "#222222"
        
        # 3D Block Helper
        def get_3d_block(width, height, depth, color, opacity=0.4, grid_res=3):
            front = Rectangle(width=width, height=height, color=color, fill_opacity=opacity, stroke_width=3)
            grid = VGroup(*[Line(front.get_left() + UP*y, front.get_right() + UP*y, color=color, stroke_width=1) 
                            for y in np.linspace(-height/2, height/2, grid_res+1)])
            grid.add(*[Line(front.get_bottom() + RIGHT*x, front.get_top() + RIGHT*x, color=color, stroke_width=1) 
                       for x in np.linspace(-width/2, width/2, grid_res+1)])
            side = Polygon(
                front.get_corner(UR), front.get_corner(UR) + [depth*0.6, depth*0.6, 0],
                front.get_corner(DR) + [depth*0.6, depth*0.6, 0], front.get_corner(DR),
                color=color, fill_opacity=opacity*0.5, stroke_width=2
            )
            top = Polygon(
                front.get_corner(UL), front.get_corner(UL) + [depth*0.6, depth*0.6, 0],
                front.get_corner(UR) + [depth*0.6, depth*0.6, 0], front.get_corner(UR),
                color=color, fill_opacity=opacity*0.5, stroke_width=2
            )
            return VGroup(front, grid, side, top)

        # 1. Pipeline Elements
        f_cube = get_3d_block(2.2, 2.2, 1.8, BLUE_PAL)
        f_lbl = Text("f (Feature Map)", color=TEXT_COL).scale(0.4).next_to(f_cube, UP, buff=0.2)
        f_dim = Text("h x w x C", color=TEXT_COL).scale(0.35).next_to(f_cube, DOWN, buff=0.1)
        f_grp = VGroup(f_cube, f_lbl, f_dim)

        z_rect = Rectangle(width=1.5, height=2.8, color=BLACK, fill_opacity=0.1, stroke_width=3)
        z_slots = VGroup(*[Line(z_rect.get_left() + UP*y, z_rect.get_right() + UP*y, stroke_width=1, color=GRAY) 
                          for y in np.linspace(-1.4, 1.4, 15)])
        z_lbl = Text("Z (Codebook)", color=TEXT_COL).scale(0.4).next_to(z_rect, UP, buff=0.2)
        z_dim = Text("V x C", color=TEXT_COL).scale(0.35).next_to(z_rect, DOWN, buff=0.1)
        z_grp = VGroup(z_rect, z_slots, z_lbl, z_dim)

        q_cube = get_3d_block(2.2, 2.2, 1.8, PINK_PAL, opacity=0.3)
        q_lbl = Text("q (Quantized Map)", color=TEXT_COL).scale(0.4).next_to(q_cube, UP, buff=0.2)
        q_dim = Text("h x w x C", color=TEXT_COL).scale(0.35).next_to(q_cube, DOWN, buff=0.1)
        q_grp = VGroup(q_cube, q_lbl, q_dim)

        VGroup(f_grp, z_grp, q_grp).arrange(RIGHT, buff=1.8).center()

        self.add(f_grp, z_grp, q_grp)
        self.wait(1)

        # 2. Sequential Transformation with randomized matching
        # Indices in Z to match for the 1st, 2nd, and 3rd tokens
        match_indices = [12, 3, 9] 

        for i in range(3):
            # Step A: Extract Cube from grid
            vector_cube = get_3d_block(0.7, 0.7, 1.8, BLUE_PAL, grid_res=0, opacity=0.9)
            # Offset position based on current token index i
            row, col = divmod(i, 3)
            cell_offset = UP*(0.75 - row*0.75) + RIGHT*(-0.75 + col*0.75)
            vector_cube.move_to(f_cube[0].get_center() + cell_offset)
            self.play(FadeIn(vector_cube), run_time=0.4)

            # Step B: Cube -> 1D Strip
            vector_strip = Rectangle(width=1.2, height=0.1, color=BLUE_PAL, fill_opacity=0.9, stroke_width=2)
            vector_strip.next_to(f_grp, RIGHT, buff=0.3)
            self.play(ReplacementTransform(vector_cube, vector_strip), run_time=0.5)

            # Step C: Match against Codebook (Top to Bottom Scan)
            target_idx = match_indices[i]
            
            # Show scanning motion
            self.play(
                vector_strip.animate.move_to(z_slots[0].get_left() + LEFT*0.2), 
                run_time=0.25
            )
            self.play(
                vector_strip.animate.move_to(z_slots[-1].get_left() + LEFT*0.2),
                run_time=0.6,
                rate_func=linear
            )
            
            # Snap to the actual random match
            selected_slot = z_slots[target_idx].copy().set_stroke(PINK_PAL, 5)
            self.play(
                vector_strip.animate.move_to(z_slots[target_idx].get_left() + LEFT*0.2),
                Indicate(selected_slot, color=PINK_PAL),
                run_time=0.4
            )

            # Step D: Strip -> Pink Quantized Cube
            quantized_cube = get_3d_block(0.7, 0.7, 1.8, PINK_PAL, grid_res=0, opacity=0.9)
            quantized_cube.move_to(vector_strip.get_center())
            self.play(ReplacementTransform(vector_strip, quantized_cube), run_time=0.4)

            # Step E: Place back to q cube
            target_cell_pos = q_cube[0].get_center() + cell_offset
            self.play(quantized_cube.animate.move_to(target_cell_pos), run_time=0.6)
            
            # Persist in the grid view
            self.add(q_cube[1][i].set_fill(PINK_PAL, opacity=0.8))
            self.play(FadeOut(quantized_cube), run_time=0.2)

        self.wait(2)