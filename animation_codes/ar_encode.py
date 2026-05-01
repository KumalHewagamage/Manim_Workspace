from manim import *

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class ImageEncodingRefined(Scene):
    def construct(self):
        # Palette mapping
        BLUE_PAL = "#00D4FF"
        TEXT_COL = "#222222"
        LABEL_SCALE = 0.6  # Unified label scale
        
        # Helper for 3D Blocks
        def get_3d_block(width, height, depth_offset, color):
            front = Rectangle(width=width, height=height, color=color, fill_opacity=0.4, stroke_width=3)
            side = Polygon(
                front.get_corner(UR), front.get_corner(UR) + [depth_offset, depth_offset, 0],
                front.get_corner(DR) + [depth_offset, depth_offset, 0], front.get_corner(DR),
                color=color, fill_opacity=0.2, stroke_width=2
            )
            top = Polygon(
                front.get_corner(UL), front.get_corner(UL) + [depth_offset, depth_offset, 0],
                front.get_corner(UR) + [depth_offset, depth_offset, 0], front.get_corner(UR),
                color=color, fill_opacity=0.2, stroke_width=2
            )
            return VGroup(front, side, top)

        # Helper for Trapezoid Encoder
        def get_trap(w, h1, h2):
            points = [[-w/2, h1/2, 0], [w/2, h2/2, 0], [w/2, -h2/2, 0], [-w/2, -h1/2, 0]]
            return Polygon(*points, color=BLACK, stroke_width=3, fill_opacity=0.1, fill_color=GRAY_B)

        # 1. Input Image Cube (H x W x 3)
        input_cube = get_3d_block(2.2, 2.2, 0.4, BLUE_PAL)
        h_label = MathTex("H", color=TEXT_COL).scale(LABEL_SCALE).next_to(input_cube, LEFT, buff=0.1)
        w_label = MathTex("W", color=TEXT_COL).scale(LABEL_SCALE).next_to(input_cube, DOWN, buff=0.1)
        d_label = MathTex("3", color=TEXT_COL).scale(LABEL_SCALE).move_to(input_cube.get_corner(UR) + [0.4, 0.2, 0])
        input_grp = VGroup(input_cube, h_label, w_label, d_label)
        input_title = MathTex("im", color=TEXT_COL).scale(0.8).next_to(input_grp, UP, buff=0.3)

        # 2. Encoder Module (Centered Trapezoid)
        encoder = get_trap(1.2, 2.0, 1.0)
        enc_txt = Text("Encoder E", color=TEXT_COL, weight=BOLD).scale(0.3).move_to(encoder)
        ratio_txt = MathTex("\\alpha = 16", color=BLUE_PAL).scale(0.6).next_to(encoder, DOWN, buff=0.2)
        encoder_grp = VGroup(encoder, enc_txt, ratio_txt)

        # 3. Output Feature Map Block (h x w x C)
        f_block = get_3d_block(0.8, 0.8, 1.4, BLUE_PAL)
        fh_label = MathTex("h", color=TEXT_COL).scale(LABEL_SCALE).next_to(f_block, LEFT, buff=0.1)
        fw_label = MathTex("w", color=TEXT_COL).scale(LABEL_SCALE).next_to(f_block, DOWN, buff=0.1)
        fc_label = MathTex("C", color=TEXT_COL).scale(LABEL_SCALE).move_to(f_block.get_corner(UR) + [0.6, 0.4, 0])
        f_grp = VGroup(f_block, fh_label, fw_label, fc_label)
        f_title = MathTex("f", color=TEXT_COL).scale(0.8).next_to(f_grp, UP, buff=0.3)

        # 4. Layout Symmetrically
        pipeline = VGroup(input_grp, encoder_grp, f_grp).arrange(RIGHT, buff=1.2)
        pipeline.center()
        # Ensure titles follow the group
        input_title.next_to(input_grp, UP, buff=0.3)
        f_title.next_to(f_grp, UP, buff=0.3)

        # 5. Animation
        self.add(input_grp, input_title)
        self.wait(0.5)

        # Arrow 1: To Encoder
        arrow1 = Arrow(input_grp.get_right(), encoder.get_left(), color=GRAY_B, stroke_width=6)
        self.play(GrowArrow(arrow1), FadeIn(encoder_grp), run_time=0.8)
        
        # Arrow 2: To Feature Map
        arrow2 = Arrow(encoder.get_right(), f_grp.get_left(), color=GRAY_B, stroke_width=6)
        self.play(
            GrowArrow(arrow2), 
            FadeIn(f_title), 
            ReplacementTransform(input_cube.copy(), f_block),
            FadeIn(fh_label), FadeIn(fw_label), FadeIn(fc_label),
            run_time=1.0
        )

        self.wait(2)