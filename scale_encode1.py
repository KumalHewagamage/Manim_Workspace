from manim import *
import numpy as np

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class VAR_1x1_Final_Labeled(Scene):
    def construct(self):
        # Palette mapping
        BLUE_PAL = "#00D4FF"   
        PINK_PAL = "#FF00FF"   
        RESIDUAL_COL = "#FF8C00" 
        TEXT_COLOR = "#222222"
        DIM_SCALE = 0.25
        
        # 3D Block Helper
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
        title = Text("VAR Stage 1: 1x1 Encoding & Residual Extraction", color=TEXT_COLOR).scale(0.5)
        title.to_edge(UP, buff=0.05) 
        self.add(title)

        # --- BLOCK 1: f ---
        f_map = get_3d_block(1.1, 1.1, 0.8, BLUE_PAL, grid_res=3)
        f_var = MathTex("f", color=TEXT_COLOR).scale(0.7)
        f_lab = Text("feature map", color=TEXT_COLOR).scale(0.25)
        f_head = VGroup(f_var, f_lab).arrange(DOWN, buff=0.05).next_to(f_map, UP, buff=0.1)
        f_dim = MathTex("h \\times w \\times C", color=TEXT_COLOR).scale(DIM_SCALE).next_to(f_map, DOWN, buff=0.1)
        f_grp = VGroup(f_map, f_head, f_dim)

        # --- BLOCK 2: r1 ---
        r1_cube = get_3d_block(0.4, 0.4, 0.8, BLUE_PAL)
        r1_var = MathTex("r_1", color=TEXT_COLOR).scale(0.7)
        r1_lab = Text("down sampled\nfeature", color=TEXT_COLOR).scale(0.22)
        r1_head = VGroup(r1_var, r1_lab).arrange(DOWN, buff=0.05).next_to(r1_cube, UP, buff=0.1)
        r1_dim = MathTex("1 \\times 1 \\times C", color=TEXT_COLOR).scale(DIM_SCALE).next_to(r1_cube, DOWN, buff=0.1)
        r1_grp = VGroup(r1_cube, r1_head, r1_dim)

        # --- BLOCK 3: Codebook ---
        cb_box = Rectangle(width=0.9, height=1.2, color=TEXT_COLOR, fill_opacity=0.05)
        cb_text = Text("Codebook Z", color=TEXT_COLOR).scale(0.25).move_to(cb_box)
        cb_dim = MathTex("V \\times C", color=TEXT_COLOR).scale(DIM_SCALE).next_to(cb_box, DOWN, buff=0.1)
        cb_grp = VGroup(cb_box, cb_text, cb_dim)

        # --- BLOCK 4: r hat ---
        r1h_cube = get_3d_block(0.4, 0.4, 0.8, PINK_PAL, opacity=0.7)
        r1h_var = MathTex(r"\hat{r}_1", color=PINK_PAL).scale(0.7)
        r1h_lab = Text("quantized\ntoken", color=PINK_PAL).scale(0.22)
        r1h_head = VGroup(r1h_var, r1h_lab).arrange(DOWN, buff=0.05).next_to(r1h_cube, UP, buff=0.1)
        r1h_dim = MathTex("1 \\times 1 \\times C", color=PINK_PAL).scale(DIM_SCALE).next_to(r1h_cube, DOWN, buff=0.1)
        r1h_grp = VGroup(r1h_cube, r1h_head, r1h_dim)

        # --- BLOCK 5: f hat ---
        fh_map = get_3d_block(1.1, 1.1, 0.8, PINK_PAL, grid_res=3, opacity=0.2)
        fh_var = MathTex(r"\hat{f}_1", color=PINK_PAL).scale(0.7)
        fh_lab = Text("upsampled", color=PINK_PAL).scale(0.25)
        fh_head = VGroup(fh_var, fh_lab).arrange(DOWN, buff=0.05).next_to(fh_map, UP, buff=0.1)
        fh_dim = MathTex("h \\times w \\times C", color=PINK_PAL).scale(DIM_SCALE).next_to(fh_map, DOWN, buff=0.1)
        fh_grp = VGroup(fh_map, fh_head, fh_dim)

        # --- BLOCK 6: R1 ---
        res_map = get_3d_block(1.1, 1.1, 0.8, RESIDUAL_COL, grid_res=3, opacity=0.6)
        res_var = MathTex(r"R_1 = f - \hat{f}_1", color=RESIDUAL_COL).scale(0.55)
        res_lab = Text("remaining\nfeatures", color=RESIDUAL_COL).scale(0.25)
        res_head = VGroup(res_var, res_lab).arrange(DOWN, buff=0.05).next_to(res_map, UP, buff=0.1)
        res_dim = MathTex("h \\times w \\times C", color=RESIDUAL_COL).scale(DIM_SCALE).next_to(res_map, DOWN, buff=0.1)
        res_grp = VGroup(res_map, res_head, res_dim)

        # --- PIPELINE LAYOUT ---
        pipeline = VGroup(f_grp, r1_grp, cb_grp, r1h_grp, fh_grp, res_grp).arrange(RIGHT, buff=0.7)
        pipeline.center().shift(DOWN * 0.1) # Adjusted shift to account for bottom labels
        self.add(pipeline[0]) 

        # --- ANIMATION SEQUENCE ---
        arr_config = {"color": GRAY, "buff": 0.05, "stroke_width": 3}
        prev = pipeline[0]
        for i in range(1, len(pipeline)):
            obj = pipeline[i]
            arrow = Arrow(prev.get_right() + RIGHT*0.1, obj.get_left() + LEFT*0.1, **arr_config)
            if i == 5: # Residual Step
                self.play(
                    GrowArrow(arrow),
                    ReplacementTransform(pipeline[4][0].copy(), obj[0]), # block to block
                    ReplacementTransform(pipeline[0][0].copy(), obj[0]), # block to block
                    FadeIn(obj[1]), FadeIn(obj[2]), # Fade in labels/dims
                    run_time=1.2
                )
            else:
                self.play(GrowArrow(arrow), FadeIn(obj), run_time=0.7)
            prev = obj
            self.wait(0.3)
        
        self.wait(2)