from manim import *

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class HighLevelARSymmetric(Scene):
    def construct(self):
        # Palette mapping
        BLUE_PAL = "#00D4FF"
        PINK_PAL = "#FF00FF"
        TEXT_COL = "#222222"
        
        # Helper for Trapezoids
        def get_trap(w, h1, h2):
            points = [[-w/2, h1/2, 0], [w/2, h2/2, 0], [w/2, -h2/2, 0], [-w/2, -h1/2, 0]]
            return Polygon(*points, color=BLACK, stroke_width=3, fill_opacity=0.1, fill_color=GRAY_B)

        # 1. Elements Creation
        in_img = Square(side_length=2.2, color=BLUE_PAL, fill_opacity=0.3, stroke_width=4)
        in_lbl = MathTex("im", color=TEXT_COL).scale(0.8).next_to(in_img, UP, buff=0.1)
        in_dim = Text("H x W x 3", color=TEXT_COL).scale(0.35).next_to(in_img, DOWN, buff=0.1)
        in_grp = VGroup(in_img, in_lbl, in_dim)

        enc = get_trap(1.0, 2.0, 1.0)
        enc_txt = Text("Encoder", color=TEXT_COL).scale(0.3).move_to(enc)
        enc_grp = VGroup(enc, enc_txt)

        f_map = Rectangle(width=0.6, height=1.0, color=BLUE_PAL, fill_opacity=0.5, stroke_width=3)
        f_lbl = MathTex("f", color=TEXT_COL).scale(0.7).next_to(f_map, UP, buff=0.1)
        f_dim = Text("h x w x C", color=TEXT_COL).scale(0.25).next_to(f_map, DOWN, buff=0.1)
        f_grp = VGroup(f_map, f_lbl, f_dim)

        ar_box = Rectangle(width=1.5, height=1.5, color=BLACK, fill_opacity=0.9)
        ar_txt = Text("AR Model", color=WHITE).scale(0.3).move_to(ar_box)
        ar_grp = VGroup(ar_box, ar_txt)

        fh_map = Rectangle(width=0.6, height=1.0, color=PINK_PAL, fill_opacity=0.5, stroke_width=3)
        fh_lbl = MathTex("\\hat{f}", color=TEXT_COL).scale(0.7).next_to(fh_map, UP, buff=0.1)
        fh_dim = Text("h x w x C", color=TEXT_COL).scale(0.25).next_to(fh_map, DOWN, buff=0.1)
        fh_grp = VGroup(fh_map, fh_lbl, fh_dim)

        dec = get_trap(1.0, 1.0, 2.0)
        dec_txt = Text("Decoder", color=TEXT_COL).scale(0.3).move_to(dec)
        dec_grp = VGroup(dec, dec_txt)

        out_img = Square(side_length=2.2, color=PINK_PAL, fill_opacity=0.3, stroke_width=4)
        out_lbl = MathTex("\\hat{im}", color=TEXT_COL).scale(0.8).next_to(out_img, UP, buff=0.1)
        out_dim = Text("H x W x 3", color=TEXT_COL).scale(0.35).next_to(out_img, DOWN, buff=0.1)
        out_grp = VGroup(out_img, out_lbl, out_dim)

        # 2. Layout Optimization
        all_objs = VGroup(in_grp, enc_grp, f_grp, ar_grp, fh_grp, dec_grp, out_grp)
        # Use a tight buffer and then force width to fill 95% of frame
        all_objs.arrange(RIGHT, buff=0.3)
        all_objs.set_width(config.frame_width - 1.0) 
        all_objs.center()

        # 3. Animation Logic
        self.add(in_grp)
        self.wait(0.5)

        current_elements = [enc_grp, f_grp, ar_grp, fh_grp, dec_grp, out_grp]
        prev_obj = in_grp
        
        for obj in current_elements:
            # Bold arrows for visibility
            arrow = Arrow(
                prev_obj.get_right() + RIGHT*0.02,
                obj.get_left() + LEFT*0.02,
                color=GRAY_B,
                stroke_width=10, # Very thick
                max_tip_length_to_length_ratio=0.35, # Large visible tips
                buff=0.05
            )
            self.play(GrowArrow(arrow), FadeIn(obj), run_time=0.6)
            prev_obj = obj
            self.wait(0.1)

        self.wait(2)