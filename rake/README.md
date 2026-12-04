pip install rich-pixels
pip install pillow
python -c "from tkinter import filedialog; from PIL import Image; from rich_pixels import Pixels; from rich.console import Console; p = filedialog.askopenfilename(); im = Image.open(p); w = 120; h = int(w * (im.height / im.width)); Console().print(Pixels.from_image_path(p, resize=(w, h)))"

instructions
w = 120 (120 pixel) 60\300

                          ▄▄▄▄▄▄▄▄▄▄
                ▄▄▄▄██████▀▀██████▀▀██████▄▄▄▄
           ▄▄███▀▀▀▀      ▄█▀    ▀█▄      ▀▀▀▀███▄▄
        ███▀▀             █   ▄▄   █             ▀▀███
        ▀▀██▄▄▄           █        █           ▄▄▄██▀▀
            ▀▀▀███▄▄▄▄▄   ▀█▄▄  ▄▄█▀   ▄▄▄▄▄███▀▀▀
                  ▀▀▀▀▀████████████████▀▀▀▀▀

 ▄▄▄   ▄▄   ▄▄▄    ▄▄▄   ▄▄  ▄   ▄ ▄▄▄▄ ▄▄▄▄▄ ▄  ▄  ▄▄▄ ▄  ▄
 █▄▄▀ █▄▄█ █        ▄▄▀ █▄▄█ █▀▄▀█ █▄▄    █   █▄▀█ █  █ █▄▀█
 █▄▄▀ █  █ ▀▄▄▄    ▄▄▄▀ █  █ █   █ █▄▄▄   █   █  █ █  █ █  █
