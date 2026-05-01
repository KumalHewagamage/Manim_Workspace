from manim import *
import numpy as np

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class VAR_2x2_Encoding(Scene):
    def construct(self):
        # Palette mapping consistent with previous slides
        BLUE_PAL = "#00D4FF"   # Continuous Active features
        PINK_PAL = "#FF00FF"   # Quantized
        RESIDUAL_COL = "#FF8C00" # Orange (Residual/Remaining features)
        TEXT_COLOR = "#222222"
        DIM_SCALE = 0.25
        
        # 3D Block Helper (Identical to previous code for consistency)
        def get_3d_block(width, height, depth, color, opacity=0.4, grid_res=0):
            front = Rectangle(width=width, height=height, color=color, fill_opacity=opacity, stroke_width=2)
            if grid_res > 0:
                grid = VGroup(*[Line(front.get_left() + UP*y, front.get_right() + UP*y, color=color, stroke_width=0.5) 
                                for y in np.linspace(-height/2, height/2, grid_res+1)])
                grid.add(*[Line(front.get_bottom() + RIGHT*x, front.get_top() + RIGHT*x, color=color, stroke_width=0.5) 
                           for x in np.linspace(-width/2, width/2, grid_res+1)])
                front = VGroup(front, grid)
            
            side = Polygon(
                front.get_corner(UR), front.get_corner(UR) + [depth*0.5, depth*0.5, 0],
                front.get_corner(DR) + [depth*0.5, depth*0.5, 0], front.get_corner(DR),
                color=color, fill_opacity=opacity*0.5, stroke_width=1
            )
            top = Polygon(
                front.get_corner(UL), front.get_corner(UL) + [depth*0.5, depth*0.5, 0],
                front.get_corner(UR) + [depth*0.5, depth*0.5, 0], front.get_corner(UR),
                color=color, fill_opacity=opacity*0.5, stroke_width=1
            )
            return VGroup(front, side, top)

        # 1. Title
        title = Text("VAR Stage 2: 2x2 Encoding & Residual Extraction", color=TEXT_COLOR).scale(0.5)
        title.to_edge(UP, buff=0.05) 
        self.add(title)

        # --- BLOCK 1: R1 (Input from previous orange block) ---
        r1_map = get_3d_block(1.1, 1.1, 0.8, RESIDUAL_COL, grid_res=3, opacity=0.6)
        r1_var = MathTex("R_1", color=RESIDUAL_COL).scale(0.7)
        r1_lab = Text("Remaining\nFeatures", color=RESIDUAL_COL).scale(0.25)
        r1_head = VGroup(r1_var, r1_lab).arrange(DOWN, buff=0.05).next_to(r1_map, UP, buff=0.1)
        r1_dim = MathTex("h \\times w \\times C", color=RESIDUAL_COL).scale(DIM_SCALE).next_to(r1_map, DOWN, buff=0.1)
        r1_grp = VGroup(r1_map, r1_head, r1_dim)

        # --- BLOCK 2: r2 (Blue, active) ---
        r2_cube = get_3d_block(0.4, 0.4, 0.8, BLUE_PAL, grid_res=1) # 2x2 grid simulated
        r2_var = MathTex("r_2", color=TEXT_COLOR).scale(0.7)
        r2_lab = Text("down sampled\nresidual", color=TEXT_COLOR).scale(0.22)
        r2_head = VGroup(r2_var, r2_lab).arrange(DOWN, buff=0.05).next_to(r2_cube, UP, buff=0.1)
        r2_dim = MathTex("2 \\times 2 \\times C", color=TEXT_COLOR).scale(DIM_SCALE).next_to(r2_cube, DOWN, buff=0.1)
        r2_grp = VGroup(r2_cube, r2_head, r2_dim)

        # --- BLOCK 3: Codebook ---
        cb_box = Rectangle(width=0.9, height=1.2, color=TEXT_COLOR, fill_opacity=0.05)
        cb_text = Text("Codebook Z", color=TEXT_COLOR).scale(0.25).move_to(cb_box)
        cb_dim = MathTex("V \\times C", color=TEXT_COLOR).scale(DIM_SCALE).next_to(cb_box, DOWN, buff=0.1)
        cb_grp = VGroup(cb_box, cb_text, cb_dim)

        # --- BLOCK 4: r hat 2 ---
        r2h_cube = get_3d_block(0.4, 0.4, 0.8, PINK_PAL, opacity=0.7, grid_res=1)
        r2h_var = MathTex(r"\hat{r}_2", color=PINK_PAL).scale(0.7)
        r2h_lab = Text("quantized\ntoken map", color=PINK_PAL).scale(0.22)
        r2h_head = VGroup(r2h_var, r2h_lab).arrange(DOWN, buff=0.05).next_to(r2h_cube, UP, buff=0.1)
        r2h_dim = MathTex("2 \\times 2 \\times C", color=PINK_PAL).scale(DIM_SCALE).next_to(r2h_cube, DOWN, buff=0.1)
        r2h_grp = VGroup(r2h_cube, r2h_head, r2h_dim)

        # --- BLOCK 5: f hat 2 ---
        f2h_map = get_3d_block(1.1, 1.1, 0.8, PINK_PAL, grid_res=3, opacity=0.2)
        f2h_var = MathTex(r"\hat{f}_2", color=PINK_PAL).scale(0.7)
        f2h_lab = Text("upsampled", color=PINK_PAL).scale(0.25)
        f2h_head = VGroup(f2h_var, f2h_lab).arrange(DOWN, buff=0.05).next_to(f2h_map, UP, buff=0.1)
        f2h_dim = MathTex("h \\times w \\times C", color=PINK_PAL).scale(DIM_SCALE).next_to(f2h_map, DOWN, buff=0.1)
        f2h_grp = VGroup(f2h_map, f2h_head, f2h_dim)

        # --- BLOCK 6: R2 (New Residual, Orange) ---
        r2_res_map = get_3d_block(1.1, 1.1, 0.8, RESIDUAL_COL, grid_res=3, opacity=0.6)
        r2_res_var = MathTex(r"R_2 = R_1 - \hat{f}_2", color=RESIDUAL_COL).scale(0.55)
        r2_res_lab = Text("Remaining\nFeatures", color=RESIDUAL_COL).scale(0.25)
        r2_res_head = VGroup(r2_res_var, r2_res_lab).arrange(DOWN, buff=0.05).next_to(r2_res_map, UP, buff=0.1)
        r2_res_dim = MathTex("h \\times w \\times C", color=RESIDUAL_COL).scale(DIM_SCALE).next_to(r2_res_map, DOWN, buff=0.1)
        r2_res_grp = VGroup(r2_res_map, r2_res_head, r2_res_dim)

        # --- PIPELINE LAYOUT (Identical spacing/shift to previous scene) ---
        pipeline = VGroup(r1_grp, r2_grp, cb_grp, r2h_grp, f2h_grp, r2_res_grp).arrange(RIGHT, buff=0.7)
        pipeline.center().shift(DOWN * 0.1) 
        
        # --- ANIMATION SEQUENCE (Starts from R1 already present) ---
        # 1. R1 is on screen from previous slide's end state.
        self.add(r1_grp) 
        self.wait(0.5)

        # Arrow config
        arr_config = {"color": GRAY, "buff": 0.05, "stroke_width": 3}
        
        # R1 -> r2 (Downsampling active orange into active blue features)
        arrow1 = Arrow(r1_grp.get_right(), r2_grp.get_left(), **arr_config)
        self.play(GrowArrow(arrow1), FadeIn(r2_grp), run_time=0.7)
        self.wait(0.2)

        # r2 -> Codebook -> r hat 2
        arrow2 = Arrow(r2_grp.get_right(), cb_grp.get_left(), **arr_config)
        arrow3 = Arrow(cb_grp.get_right(), r2h_grp.get_left(), **arr_config)
        self.play(GrowArrow(arrow2), FadeIn(cb_grp))
        self.play(GrowArrow(arrow3), FadeIn(r2h_grp))
        self.wait(0.3)

        # r hat 2 -> f hat 2 (Upsampling)
        arrow4 = Arrow(r2h_grp.get_right(), f2h_grp.get_left(), **arr_config)
        self.play(GrowArrow(arrow4), FadeIn(f2h_grp), run_time=0.7)
        self.wait(0.4)

        # Residual Step (Combine R1 and f hat 2 into new orange block R2)
        arrow5 = Arrow(f2h_grp.get_right(), r2_res_grp.get_left(), **arr_config)
        self.play(
            GrowArrow(arrow5),
            # Transform of R1 and f_hat copies into the new residual block
            ReplacementTransform(f2h_grp[0].copy(), r2_res_grp[0]), 
            ReplacementTransform(r1_grp[0].copy(), r2_res_grp[0]), 
            FadeIn(r2_res_grp[1]), FadeIn(r2_res_grp[2]), # Fade in labels/dims
            run_time=1.2
        )
        
        self.wait(2)