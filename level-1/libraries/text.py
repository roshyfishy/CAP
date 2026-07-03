# Thank you Copilot and patorjk.com for this masterpiece!

ascii_art = r"""
________  .__       .__                 ___________     ___.   .__           _________                                                      .___._.
\______ \ |__| ____ |__| ____    ____   \__    ___/____ \_ |__ |  |   ____   \_   ___ \  ____   ____   ________ __   ___________   ____   __| _/| |
 |    |  \|  |/    \|  |/    \  / ___\    |    |  \__  \ | __ \|  | _/ __ \  /    \  \/ /  _ \ /    \ / ____/  |  \_/ __ \_  __ \_/ __ \ / __ | | |
 |    `   \  |   |  \  |   |  \/ /_/  >   |    |   / __ \| \_\ \  |_\  ___/  \     \___(  <_> )   |  < <_|  |  |  /\  ___/|  | \/\  ___// /_/ |  \|
/_______  /__|___|  /__|___|  /\___  /    |____|  (____  /___  /____/\___  >  \______  /\____/|___|  /\__   |____/  \___  >__|    \___  >____ |  __
        \/        \/        \//_____/                  \/    \/          \/          \/            \/    |__|           \/            \/     \/  \/
"""

def print_vibrant_repeating_gradient(art_text=ascii_art):
    # The high-intensity neon colors from the website palette
    neon_palette = [
        (255, 0, 100),   # Neon Hot Pink/Red
        (255, 110, 0),   # Neon Orange
        (240, 255, 0),   # Vibrant Yellow
        (0, 255, 50),    # Electric Green
        (0, 230, 255),   # Neon Cyan
        (180, 0, 255)    # Intense Purple/Magenta
    ]
    
    bold_bright = "\033[1m"  # Forces the highest brightness channel
    reset = "\033[0m"
    
    for line in art_text.splitlines():
        # Keep empty structural spacing intact
        if not line.strip():
            print(line)
            continue
            
        colored_line = ""
        for i, char in enumerate(line):
            # Old style: cycle through the colors rapidly character-by-character
            r, g, b = neon_palette[i % len(neon_palette)]
            
            # Combine bold/bright attribute with 24-bit True Color
            true_color_code = f"\033[1;38;2;{r};{g};{b}m"
            colored_line += f"{true_color_code}{char}"
            
        print(colored_line + reset)