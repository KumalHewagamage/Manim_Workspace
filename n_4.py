from manim import *

# Set the 16:4 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class VARComplexityStepByStep(Scene):
    def construct(self):
        TEXT_COLOR = "#222222"
        MATH_CYAN = "#00D4FF"
        MATH_PINK = "#FF00FF"
        
        # 1. Title
        title = Text("VAR Efficiency: The Path to O(n⁴)", color=TEXT_COLOR).scale(0.55)
        title.to_edge(UP, buff=0.1)
        self.add(title)

        # 2. Step 1: Logarithmic Steps
        step1 = MathTex(
            "\\text{1. Scale Count: }", "K = \\log_{\\alpha}(n) + 1",
            color=TEXT_COLOR
        ).scale(0.65).shift(UP * 0.6)
        step1[1].set_color(MATH_CYAN)
        
        # 3. Step 2: Tokens per Scale
        step2 = MathTex(
            "\\text{2. Tokens at Scale } k: ", "N_k = \\alpha^{2k}",
            color=TEXT_COLOR
        ).scale(0.65).next_to(step1, DOWN, buff=0.3)
        step2[1].set_color(MATH_CYAN)

        # 4. Step 3: Quadratic Cost
        step3 = MathTex(
            "\\text{3. Attention Cost: }", "(N_k)^2 = (\\alpha^{2k})^2 = \\alpha^{4k}",
            color=TEXT_COLOR
        ).scale(0.65).next_to(step2, DOWN, buff=0.3)
        step3[1].set_color(MATH_PINK)

        # Animation Sequence
        self.play(Write(step1))
        self.wait(1)
        self.play(Write(step2))
        self.wait(1)
        self.play(Write(step3))
        self.wait(2)

        # 5. Final Transformation to O(n4)
        self.play(FadeOut(step1), FadeOut(step2), FadeOut(step3))
        
        final_sum = MathTex(
            "T(n) = \\sum_{k=0}^{K-1} \\alpha^{4k}", "\\approx", "O(n^4)",
            color=TEXT_COLOR
        ).scale(1.1)
        final_sum[2].set_color(MATH_PINK)
        
        self.play(Write(final_sum))
        box = SurroundingRectangle(final_sum[2], color=MATH_PINK, buff=0.2)
        
        note = Text("Standard AR Complexity: O(n⁶)", color=GRAY).scale(0.35).next_to(final_sum, DOWN, buff=0.4)
        
        self.play(Create(box), FadeIn(note))
        self.wait(3)