from manim import *
import numpy as np

config.background_color = WHITE

class VisualizeMotionImageGeneration(Scene):
    def construct(self):
        # Color Scheme
        C_ENCODER = "#FFB6C1"  # Pink/Salmon
        C_CLS = "#BA55D3"      # Purple
        C_MEAN = "#00CED1"     # Cyan
        C_MAX = "#FF8C00"      # Orange
        C_PCD_HUMAN = "#3355FF" # Blue
        TEXT_COL = BLACK

        # --- 1. HUMAN POINT CLOUD ---
        def get_human_pcd(center=ORIGIN, scale=1.0):
            pcd = VGroup()
            parts = [
                (Circle(radius=0.15).shift(UP * 1.0), 30),      # Head
                (Ellipse(width=0.4, height=0.9).shift(UP * 0.4), 100), # Torso
                (Rectangle(width=0.1, height=0.7).shift(LEFT * 0.15 + DOWN * 0.3), 30),  # L Leg
                (Rectangle(width=0.1, height=0.7).shift(RIGHT * 0.15 + DOWN * 0.3), 30), # R Leg
                (Line(UP*0.7, UP*0.3).shift(LEFT*0.3), 20),    # L Arm
                (Line(UP*0.7, UP*0.3).shift(RIGHT*0.3), 20)    # R Arm
            ]
            for shape, count in parts:
                for _ in range(count):
                    point = shape.get_all_points()[np.random.randint(0, len(shape.get_all_points()))]
                    jitter = np.random.normal(0, 0.04, 3)
                    pcd.add(Dot(point=point + jitter, radius=0.02, color=C_PCD_HUMAN))
            
            return pcd.scale(scale).move_to(center)

        # --- 2. SPATIAL ENCODER ---
        encoder_shape = Polygon(
            [-1.0, 1.5, 0], [1.0, 1.0, 0], [1.0, -1.0, 0], [-1.0, -1.5, 0],
            color=BLACK, stroke_width=2, fill_color=C_ENCODER, fill_opacity=0.9
        )
        
        encoder_label = VGroup(
            Text("Spatial", color=TEXT_COL, font_size=28),
            Text("Encoder", color=TEXT_COL, font_size=28),
            MathTex(r"\mathbf{V}_s", color=TEXT_COL, font_size=32)
        ).arrange(DOWN, buff=0.1).move_to(encoder_shape)
        spatial_encoder = VGroup(encoder_shape, encoder_label).move_to(UP * 1.5)

        # --- 3. STAGGERED TOKEN STACK HELPER ---
        def create_token_stack(label_text="Frame 1"):
            names = ["CLS", "Mean", "Max"]
            colors = [C_CLS, C_MEAN, C_MAX]
            stack = VGroup()
            
            for i, (name, col) in enumerate(zip(names, colors)):
                rect = Rectangle(width=0.5, height=3.0, color=BLACK, fill_color=col, fill_opacity=1, stroke_width=1.5)
                rect.shift(RIGHT * (i * 0.25) + DOWN * (i * 0.25))
                txt = Text(name, color=WHITE, font_size=14).rotate(90*DEGREES).move_to(rect)
                stack.add(VGroup(rect, txt))
            
            title = Text(label_text, color=TEXT_COL, font_size=20).next_to(stack, UP, buff=0.3)
            return VGroup(stack, title)

        # --- 4. ANIMATION SEQUENCE ---
        self.play(FadeIn(spatial_encoder))

        frame_stacks = VGroup()
        x_positions = [-3.8, -1.2, 1.4, 4.4]
        frame_names = ["Frame 1", "Frame 2", "Frame 3", "Frame N"]

        for i in range(3):
            current_pcd = get_human_pcd(center=LEFT * 5.0 + UP * 1.5, scale=1.0)
            self.play(FadeIn(current_pcd), run_time=0.4)
            
            self.play(
                current_pcd.animate.move_to(spatial_encoder.get_center()).scale(0.2).set_opacity(0),
                run_time=0.6
            )
            
            new_stack = create_token_stack(frame_names[i]).scale(0.7)
            new_stack.next_to(spatial_encoder, RIGHT, buff=0.2)
            
            # Step 1: Eject straight horizontally to increase distance from encoder
            self.play(FadeIn(new_stack), new_stack.animate.shift(RIGHT * 2.5), run_time=0.4)
            # Step 2: Drop down to the timeline position
            self.play(new_stack.animate.move_to([x_positions[i], -1.8, 0]), run_time=0.5)
            
            frame_stacks.add(new_stack)
            self.remove(current_pcd)

        # Show the "..." and Frame T
        dots = Text("...", color=TEXT_COL, font_size=36).move_to([2.9, -1.8, 0])
        final_t = create_token_stack("Frame N").scale(0.7).move_to([x_positions[3], -1.8, 0])
        
        self.play(Write(dots), FadeIn(final_t))
        frame_stacks.add(final_t) 
        
        # Initial Feature Dim Label
        dim_label_initial = Text("Feature dim", color=TEXT_COL, font_size=18).rotate(90*DEGREES)
        dim_label_initial.next_to(frame_stacks[0], LEFT, buff=0.2)
        self.play(Write(dim_label_initial))
        self.wait(1)

        # --- 5. STACKING AND FINAL TRANSFORMATION ---
        # Clear the background elements
        self.play(
            FadeOut(spatial_encoder), 
            FadeOut(dim_label_initial), 
            FadeOut(dots),
            run_time=0.6
        )

        # First, pack the frames tightly to show them "stacking" along the time axis
        self.play(
            frame_stacks.animate.arrange(RIGHT, buff=0.1).center(),
            run_time=1.0
        )
        self.wait(0.5)

        # Construct the final 3 overlapping tensor planes
        final_tensors = VGroup()
        colors = [C_CLS, C_MEAN, C_MAX]
        labels = ["CLS", "Mean", "Max"]
        
        for i, (col, lbl) in enumerate(zip(colors, labels)):
            plane = Rectangle(width=6.0, height=3.5, color=BLACK, fill_color=col, fill_opacity=0.9, stroke_width=2)
            plane.shift(DOWN * (i * 0.4) + RIGHT * (i * 0.4))
            plane_label = Text(lbl, color=WHITE, font_size=20).move_to(plane.get_corner(UL) + RIGHT*0.6 + DOWN*0.4)
            final_tensors.add(VGroup(plane, plane_label))
        
        final_tensors.center()

        # Crossfade from the packed stacks to the planes to prevent stretching
        self.play(
            FadeOut(frame_stacks, scale=0.9),
            FadeIn(final_tensors, scale=1.05),
            run_time=1.2
        )

        # Final Labels and Equations
        brace_t = Brace(final_tensors, DOWN, color=GRAY)
        label_t = Tex("Num Frames (N)", color=TEXT_COL, font_size=24).next_to(brace_t, DOWN)
        
        brace_d = Brace(final_tensors, LEFT, color=GRAY)
        label_d = Tex("Feature dim (D)", color=TEXT_COL, font_size=24).rotate(90*DEGREES).next_to(brace_d, LEFT)
        
        result_text = Tex(r"Motion Image $\mathbf{H}_s \in \mathbb{R}^{3 \times D \times N}$", color=TEXT_COL, font_size=38).to_edge(UP)
        
        self.play(
            Write(result_text),
            Create(brace_t), Write(label_t),
            Create(brace_d), Write(label_d)
        )
        self.wait(3)