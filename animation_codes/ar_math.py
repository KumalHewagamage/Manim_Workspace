from manim import *

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class AREquation(Scene):
    def construct(self):
        # Palette mapping from previous slides
        CONTEXT_COLOR = "#00D4FF"  # Cyan (Prefix/Context)
        TARGET_COLOR = "#FF00FF"   # Pink (Current Token)
        TEXT_COLOR = "#222222"     # Charcoal
        
        # 1. Title
        title = Text("Autoregressive Equation", color=TEXT_COLOR).scale(0.5)
        title.to_edge(UP, buff=0.2)
        self.add(title)

        # LaTeX scale
        L_SCALE = 0.8

        # --- STEP 1: p(x1, x2) ---
        eq1 = MathTex(
            "p(x_1, x_2)", "=", "p(x_1)", "p(", "x_2", "|", "x_1", ")",
            color=TEXT_COLOR
        ).scale(L_SCALE).shift(UP * 0.5)
        
        # Color specific parts
        eq1[4].set_color(TARGET_COLOR)   # x2 is target
        eq1[6].set_color(CONTEXT_COLOR)  # x1 is context
        
        self.play(Write(eq1))
        self.wait(1)

        # --- STEP 2: p(x1, x2, x3) ---
        eq2 = MathTex(
            "p(x_1, x_2, x_3)", "=", "p(x_1)p(x_2|x_1)", "p(", "x_3", "|", "x_1, x_2", ")",
            color=TEXT_COLOR
        ).scale(L_SCALE).next_to(eq1, DOWN, buff=0.4)
        
        eq2[4].set_color(TARGET_COLOR)   # x3 is target
        eq2[6].set_color(CONTEXT_COLOR)  # x1, x2 is context
        
        self.play(TransformMatchingShapes(eq1.copy(), eq2))
        self.wait(1)

        # --- STEP 3: p(x1, x2, x3, x4) ---
        eq3 = MathTex(
            "p(x_1, x_2, x_3, x_4)", "=", "p(x_1) \dots p(x_3|x_1,x_2)", "p(", "x_4", "|", "x_1, x_2, x_3", ")",
            color=TEXT_COLOR
        ).scale(L_SCALE).next_to(eq2, DOWN, buff=0.4)
        
        eq3[4].set_color(TARGET_COLOR)   # x4 is target
        eq3[6].set_color(CONTEXT_COLOR)  # x1, x2, x3 is context
        
        self.play(TransformMatchingShapes(eq2.copy(), eq3))
        self.wait(1.5)

        # --- FINAL STEP: Collapse into PI Notation ---
        self.play(FadeOut(eq1), FadeOut(eq2), FadeOut(eq3))
        
        # The Paper's Equation 1 
        final_eq = MathTex(
            "p(x_1, x_2, \dots, x_T)", "=", "\\prod_{t=1}^{T}", "p(", "x_t", "|", "x_1, x_2, \dots, x_{t-1}", ")",
            color=TEXT_COLOR
        ).scale(1.2)
        
        final_eq[4].set_color(TARGET_COLOR)   # xt
        final_eq[6].set_color(CONTEXT_COLOR)  # x1...xt-1
        
        self.play(Write(final_eq))
        
        # Surrounding Box for Emphasis
        box = SurroundingRectangle(final_eq, color=TEXT_COLOR, buff=0.2, stroke_width=2)
        eq_label = Text("Equation (1)", color=TEXT_COLOR).scale(0.3).next_to(box, UP)
        
        self.play(Create(box), FadeIn(eq_label))
        self.wait(3)