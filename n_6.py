from manim import *

# Set the 4:1 aspect ratio and white background
config.frame_width = 16
config.frame_height = 4
config.background_color = WHITE

class ComplexityDerivation(Scene):
    def construct(self):
        TEXT_COL = "#222222"
        MATH_COL = "#00D4FF"  # Cyan
        HIGHLIGHT_COL = "#FF00FF" # Pink
        
        # 1. Title
        title = Text("Complexity of Standard AR: O(n⁶)", color=TEXT_COL).scale(0.5)
        title.to_edge(UP, buff=0.2)
        self.add(title)

        # 2. Step 1: Total Tokens
        step1 = MathTex(
            "\\text{Total Tokens } N = n \\times n = ", "n^2",
            color=TEXT_COL
        ).scale(0.7).shift(UP * 0.4)
        step1[1].set_color(MATH_COL)
        
        self.play(Write(step1))
        self.wait(1)

        # 3. Step 2: Attention Cost per Token i
        step2 = MathTex(
            "\\text{At step } i, \\text{ Attention Cost } \\approx ", "i^2",
            color=TEXT_COL
        ).scale(0.7).next_to(step1, DOWN, buff=0.4)
        step2[1].set_color(HIGHLIGHT_COL)
        
        self.play(Write(step2))
        self.wait(1)

        # 4. Step 3: Total Summation
        self.play(FadeOut(step1), FadeOut(step2))
        
        summation = MathTex(
            "T(n) = ", "\\sum_{i=1}^{n^2}", "i^2",
            color=TEXT_COL
        ).scale(0.9)
        summation[1].set_color(MATH_COL)
        summation[2].set_color(HIGHLIGHT_COL)
        
        self.play(Write(summation))
        self.wait(1)

        # 5. Final Equation (Equation 17 from paper)
        final_eq = MathTex(
            "T(n) = \\frac{1}{6}", "n^2(n^2+1)(2n^2+1)", "\\sim", "O(n^6)",
            color=TEXT_COL
        ).scale(0.9)
        final_eq[1].set_color(MATH_COL)
        final_eq[3].set_color(HIGHLIGHT_COL)

        self.play(Transform(summation, final_eq))
        
        # Surrounding Box
        box = SurroundingRectangle(summation, color=HIGHLIGHT_COL, buff=0.2)
        self.play(Create(box))
        self.wait(2)