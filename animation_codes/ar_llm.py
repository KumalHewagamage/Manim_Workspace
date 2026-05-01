from manim import *

# Set the aspect ratio to 4:1 and background to white
config.frame_width = 16
config.frame_height = 4
# Explicit pixel size to enforce a 4:1 output (useful for renderers)
config.pixel_width = 1920
config.pixel_height = 480
config.background_color = WHITE

class LLMGeneration(Scene):
    def construct(self):
        # Tokens from the VAR paper's AR example [cite: 19-22]
        tokens_text = ["The", "cat", "sat", "by", "him", "was", "black"]
        
        # UI Elements: Group to hold the boxes
        token_group = VGroup()
        
        # Custom Palette from the uploaded image
        CONTEXT_COLOR = "#00D4FF"  # Bright Cyan/Blue
        GEN_COLOR = "#FF00FF"      # Vibrant Magenta/Pink
        TEXT_COLOR = "#222222"     # Soft charcoal for readability
        BOX_STOKE_WIDTH = 3

        # Title - Scaled down for the 4:1 compact view
        title = Text("Next-Token Prediction (Standard AR)", color=TEXT_COLOR).scale(0.5)
        # Slightly loosen top padding so title isn't too tight to the border
        title.to_edge(UP, buff=0.12)
        self.add(title)

        # Loop through each token to simulate the autoregressive process [cite: 107, 108]
        for i in range(len(tokens_text)):
            # 1. Create the new token box
            new_box = Rectangle(width=1.5, height=0.9, color=TEXT_COLOR, stroke_width=BOX_STOKE_WIDTH)
            new_text = Text(tokens_text[i], color=TEXT_COLOR).scale(0.5)
            new_text.move_to(new_box.get_center())
            
            new_token = VGroup(new_box, new_text)
            
            # Position the new token in a horizontal line [cite: 34, 35]
            # Move the first token inward from the extreme left and increase spacing
            if i == 0:
                new_token.move_to(LEFT * 6.0 + DOWN * 0.2)
            else:
                # Moderate inter-token spacing for readability
                new_token.next_to(token_group, RIGHT, buff=0.12)

            # 2. Highlight Context (tokens 0 to i-1) 
            if i > 0:
                # Loosen the highlight padding slightly for better separation
                context_rect = SurroundingRectangle(
                    token_group,
                    color=CONTEXT_COLOR,
                    buff=0.06,
                    stroke_width=4,
                )
                context_label = Text("Context (Prefix)", color=CONTEXT_COLOR, weight=BOLD).scale(0.3)
                context_label.next_to(context_rect, UP, buff=0.1)
                
                # Show the model predicting the next token
                self.play(Create(context_rect), FadeIn(context_label), run_time=0.4)
                self.wait(0.1)

                # 3. Highlight Generation (the new token) [cite: 113]
                # Loosen padding around the generated token highlight for clarity
                gen_rect = SurroundingRectangle(
                    new_token,
                    color=GEN_COLOR,
                    buff=0.06,
                    stroke_width=4,
                )
                gen_label = Text("Next Token", color=GEN_COLOR, weight=BOLD).scale(0.3)
                gen_label.next_to(gen_rect, UP, buff=0.1)

                self.play(
                    FadeIn(new_token),
                    Create(gen_rect),
                    FadeIn(gen_label),
                    run_time=0.6
                )
                self.wait(0.3)
                
                # Cleanup highlights for the next iteration
                self.play(
                    FadeOut(context_rect), 
                    FadeOut(context_label),
                    FadeOut(gen_rect),
                    FadeOut(gen_label),
                    run_time=0.3
                )
            else:
                # First token generation [cite: 130]
                self.play(FadeIn(new_token))

            token_group.add(new_token)

        self.wait(2)